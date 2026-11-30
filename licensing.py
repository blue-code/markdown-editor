"""Pro 애드온 라이선스 판정 — 스토어 호출과 분리된 순수 도메인 로직.

판정 규칙은 하나다: Pro 애드온(Durable) 라이선스가 활성이면 Pro.
앱 본체 라이선스(IsActive && !IsTrial)는 일부러 보지 않는다. 앱 가격이 Free 가 되면
신규 설치자도 앱 라이선스가 정식(IsTrial=False)으로 나와서, 그 규칙을 두면 전원이 Pro 가 된다.
2026-11-30 Earnings 리포트상 앱 본체 유료 판매가 0건이라 보호할 기존 구매자가 없다는 판단(B안).
가격 전환 직전에 획득 보고서를 다시 확인한다 — conductor/tracks/track_20261130_free_pro_addon 참고.

스토어 쪽 구현은 store_gateway.py. 여기서는 Gateway 를 덕 타이핑으로만 쓴다:
    addon_licenses() -> [(in_app_offer_token, is_active), ...]   실패 시 StoreUnavailable
    price() -> str | None
    purchase() -> PurchaseResult            (블로킹 구매 — 개발용·테스트 대역만 구현)
    find_pro_product() / begin_purchase()   (실제 스토어 구매 — pro_ui.LicenseController 가 UI 쓰레드에서 시작)
    developer: bool   (패키지 밖 개발 실행이면 True)
"""

import json
from dataclasses import dataclass
from enum import Enum

# Partner Center 애드온 "제품 ID". Store ID(9N...)는 애드온을 다시 만들면 바뀌니 코드에 박지 않는다
PRO_ADDON_TOKEN = "nebulanote_pro"


class StoreUnavailable(Exception):
    """스토어 응답을 못 받았다(오프라인·타임아웃·서비스 오류). 캐시로 넘어가라는 신호."""


@dataclass(frozen=True)
class Entitlement:
    is_pro: bool
    # addon | developer | free — 정보 창에 그대로 보여 줘 실제 스토어에서 판정 근거를 확인할 수 있게 한다
    source: str
    from_cache: bool = False


FREE = Entitlement(False, "free")


def entitlement_from_addons(addon_licenses):
    for token, is_active in addon_licenses:
        if token == PRO_ADDON_TOKEN and is_active:
            return Entitlement(True, "addon")
    return FREE


class PurchaseResult(Enum):
    PURCHASED = "purchased"
    ALREADY_OWNED = "already_owned"
    CANCELLED = "cancelled"
    NETWORK_ERROR = "network_error"
    FAILED = "failed"
    # 애드온이 아직 인증 전이거나 그 지역에서 안 팔 때 — 상품 목록에 안 나온다
    UNAVAILABLE = "unavailable"

    @property
    def unlocks(self):
        return self in (PurchaseResult.PURCHASED, PurchaseResult.ALREADY_OWNED)


# StorePurchaseStatus: Succeeded=0, AlreadyPurchased=1, NotPurchased=2, NetworkError=3, ServerError=4
_STORE_STATUS = {
    0: PurchaseResult.PURCHASED,
    1: PurchaseResult.ALREADY_OWNED,
    2: PurchaseResult.CANCELLED,
    3: PurchaseResult.NETWORK_ERROR,
    4: PurchaseResult.FAILED,
}


def map_purchase_status(code):
    return _STORE_STATUS.get(int(code), PurchaseResult.FAILED)


class LicenseCache:
    """마지막으로 확인한 판정을 홈 디렉터리 파일에 둔다.

    오프라인에서도 산 사람이 계속 Pro 로 쓰게 하려는 용도. 파일을 고치면 Pro 가 열리지만,
    $3 앱에 서버 검증을 붙이는 비용이 더 크다고 봤다. 온라인이 되면 스토어 응답으로 덮어쓴다.
    """

    def __init__(self, path):
        self.path = path

    def load(self):
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return Entitlement(bool(data["is_pro"]), str(data["source"]), from_cache=True)
        except (OSError, ValueError, KeyError, TypeError):
            return None

    def save(self, entitlement):
        try:
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump({"is_pro": entitlement.is_pro, "source": entitlement.source}, f)
        except OSError:
            pass


class ProLicenseService:
    """판정·캐시·구매를 묶는 도메인 서비스. 스토어 호출이 블로킹이라 UI 스레드 밖에서 부른다."""

    def __init__(self, gateway, cache):
        self.gateway = gateway
        self.cache = cache
        self.current = cache.load() or FREE

    def refresh(self):
        try:
            entitlement = entitlement_from_addons(self.gateway.addon_licenses())
        except StoreUnavailable:
            # 스토어가 답을 못 하면 마지막 판정 유지 — 산 사람이 비행기 안에서 잠기면 안 된다.
            # 파일을 다시 읽지 않는다: 시작할 때 이미 캐시를 읽었고, 그 뒤 구매로 올라간 판정은
            # 캐시 쓰기가 실패했어도 메모리에 남아 있어야 한다 (Codex 리뷰 지적)
            return self.current
        if entitlement.is_pro and getattr(self.gateway, "developer", False):
            entitlement = Entitlement(True, "developer")
        self._set(entitlement)
        return entitlement

    def restore(self):
        # Durable 은 계정에 묶여 있어 "복원"은 라이선스를 다시 읽는 것으로 충분하다
        return self.refresh()

    def price(self):
        try:
            return self.gateway.price()
        except StoreUnavailable:
            return None

    def purchase(self):
        """블로킹 구매(개발용 게이트웨이·테스트). 실제 스토어는 UI 쓰레드에서 시작해 finish_purchase 로 끝낸다."""
        try:
            result = self.gateway.purchase()
        except StoreUnavailable:
            return PurchaseResult.FAILED
        return self.finish_purchase(result)

    def finish_purchase(self, result):
        """스토어 결제 결과를 판정에 반영한다. 라이선스 재조회가 있어 워커 쓰레드에서 부른다."""
        if result.unlocks:
            self.refresh()
            if not self.current.is_pro:
                # 결제 직후 라이선스 캐시가 늦게 갱신되는 경우가 있다 — 스토어의 구매 성공 응답을 믿는다
                self._set(Entitlement(True, "addon"))
        return result

    def _set(self, entitlement):
        self.current = entitlement
        self.cache.save(entitlement)
