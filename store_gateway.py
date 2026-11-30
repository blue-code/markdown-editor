"""Microsoft Store(Windows.Services.Store) 호출부 — licensing.ProLicenseService 의 Gateway 구현.

pywinrt 의 비동기 호출을 쓰레드 안에서 asyncio.run 으로 끝까지 기다리는 블로킹 함수로 감쌌다.
UI 는 이 함수들을 워커 쓰레드에서 부른다(markdown_editor.LicenseController).

패키지 밖(개발 실행, NSIS 설치본, macOS)은 스토어 라이선스가 없으니 DeveloperGateway 로 전부 연다.
배포 채널이 사실상 스토어 하나라 그 밖의 실행 파일은 개발자 손에만 있다는 전제.
NEBULA_NOTE_LICENSE=free 로 실행하면 무료 사용자 화면을 그대로 재현한다(UI 점검·스크린숏용).
"""

import asyncio
import os

from licensing import PRO_ADDON_TOKEN, PurchaseResult, StoreUnavailable, map_purchase_status

# 라이선스 조회는 오프라인이면 OS 캐시로 금방 끝난다. 그래도 서비스가 멈춘 경우를 대비한 상한
QUERY_TIMEOUT_SECONDS = 15


def addon_pairs(add_on_licenses):
    """StoreAppLicense.add_on_licenses(맵) → [(token, is_active)]. 키는 SKU Store ID 라 쓰지 않는다."""
    return [(lic.in_app_offer_token, bool(lic.is_active)) for lic in add_on_licenses.values()]


def find_pro_product(products):
    """GetAssociatedStoreProducts 결과 맵에서 Pro 애드온을 찾는다. 인증 전이면 None."""
    for product in products.values():
        if product.in_app_offer_token == PRO_ADDON_TOKEN:
            return product
    return None


class WinRTStoreGateway:
    developer = False

    def __init__(self, hwnd_provider):
        # 데스크톱 앱은 StoreContext 를 창 핸들로 초기화해야 결제 창이 그 창 위에 뜬다
        self._hwnd_provider = hwnd_provider
        self._context = None

    def _store(self):
        import winrt.windows.services.store as store
        return store

    def _ctx(self):
        if self._context is None:
            from winrt._winrt import initialize_with_window
            self._context = self._store().StoreContext.get_default()
            initialize_with_window(self._context, int(self._hwnd_provider()))
        return self._context

    def _run(self, coro_factory, timeout=QUERY_TIMEOUT_SECONDS):
        async def runner():
            if timeout is None:
                return await coro_factory()
            return await asyncio.wait_for(coro_factory(), timeout)
        try:
            return asyncio.run(runner())
        except StoreUnavailable:
            raise
        except Exception as exc:  # WinRT 는 HRESULT 를 OSError 로, 타임아웃은 TimeoutError 로 올린다
            raise StoreUnavailable(repr(exc)) from exc

    def addon_licenses(self):
        async def query():
            license_ = await self._ctx().get_app_license_async()
            return addon_pairs(license_.add_on_licenses)
        return self._run(query)

    async def _pro_product(self):
        result = await self._ctx().get_associated_store_products_async(["Durable"])
        return find_pro_product(result.products)

    def find_pro_product(self):
        """워커 쓰레드용. 인증 전이거나 판매 지역이 아니면 None."""
        return self._run(self._pro_product)

    def price(self):
        async def query():
            product = await self._pro_product()
            return product.price.formatted_price if product else None
        return self._run(query)

    def begin_purchase(self, product, on_result):
        """반드시 UI 쓰레드에서 부른다 — RequestPurchaseAsync 는 UI 쓰레드 호출이 계약이다.

        결제 창은 사용자가 닫을 때까지 떠 있으므로 기다리지 않고 완료 콜백으로 결과를 넘긴다.
        콜백은 WinRT 쓰레드에서 올 수 있으니 on_result 는 쓰레드 안전해야 한다(Qt 시그널 emit 권장).
        """
        operation = product.request_purchase_async()

        def completed(op, status):
            on_result(purchase_result_from_operation(op, status))

        operation.completed = completed


# AsyncStatus: Started=0, Completed=1, Canceled=2, Error=3
_ASYNC_COMPLETED = 1


def purchase_result_from_operation(operation, status):
    if int(status) != _ASYNC_COMPLETED:
        return PurchaseResult.FAILED
    try:
        return map_purchase_status(operation.get_results().status)
    except Exception:  # get_results 가 HRESULT 를 올리는 경우
        return PurchaseResult.FAILED


class DeveloperGateway:
    """패키지 밖 실행용. 기본은 Pro, simulate_free 면 무료 상태에서 시작해 '구매'로 풀린다."""

    developer = True

    def __init__(self, simulate_free=False):
        self._owned = not simulate_free
        self.developer = not simulate_free

    def addon_licenses(self):
        return [(PRO_ADDON_TOKEN, True)] if self._owned else []

    def price(self):
        return "$2.99 (dev)"

    def purchase(self):
        self._owned = True
        return PurchaseResult.PURCHASED

    def find_pro_product(self):
        return "dev-product"

    def begin_purchase(self, product, on_result):
        on_result(self.purchase())


def create_gateway(packaged, hwnd_provider, environ=None):
    environ = os.environ if environ is None else environ
    if packaged:
        return WinRTStoreGateway(hwnd_provider)
    return DeveloperGateway(simulate_free=environ.get("NEBULA_NOTE_LICENSE", "").lower() == "free")
