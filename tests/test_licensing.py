import json
import os
import tempfile
import unittest

from licensing import (
    PRO_ADDON_TOKEN,
    Entitlement,
    LicenseCache,
    ProLicenseService,
    PurchaseResult,
    StoreUnavailable,
    entitlement_from_addons,
    map_purchase_status,
)


class FakeGateway:
    """스토어 대역. 응답을 미리 정해 두고, 호출 횟수를 센다."""

    def __init__(self, addons=None, price="$2.99", purchase_result=PurchaseResult.PURCHASED,
                 fail=False, developer=False):
        self.addons = addons or []
        self.price_text = price
        self.purchase_result = purchase_result
        self.fail = fail
        self.developer = developer
        self.purchase_calls = 0

    def addon_licenses(self):
        if self.fail:
            raise StoreUnavailable("offline")
        return list(self.addons)

    def price(self):
        if self.fail:
            raise StoreUnavailable("offline")
        return self.price_text

    def purchase(self):
        self.purchase_calls += 1
        if self.purchase_result in (PurchaseResult.PURCHASED, PurchaseResult.ALREADY_OWNED):
            self.addons = [(PRO_ADDON_TOKEN, True)]
        return self.purchase_result


class EntitlementRuleTest(unittest.TestCase):
    def test_active_pro_addon_unlocks_pro(self):
        ent = entitlement_from_addons([(PRO_ADDON_TOKEN, True)])
        self.assertTrue(ent.is_pro)
        self.assertEqual(ent.source, "addon")

    def test_inactive_pro_addon_is_free(self):
        # 환불되면 스토어가 IsActive=false 로 돌려준다
        self.assertFalse(entitlement_from_addons([(PRO_ADDON_TOKEN, False)]).is_pro)

    def test_other_addon_does_not_unlock_pro(self):
        self.assertFalse(entitlement_from_addons([("something_else", True)]).is_pro)

    def test_no_addons_is_free(self):
        ent = entitlement_from_addons([])
        self.assertFalse(ent.is_pro)
        self.assertEqual(ent.source, "free")

    def test_app_license_alone_never_grants_pro(self):
        # 앱이 무료가 되면 신규 설치자도 앱 라이선스가 IsActive=True, IsTrial=False 로 나온다.
        # 그래서 앱 본체 라이선스는 판정 입력에서 아예 뺐다 — 함수가 애드온 목록만 받는 것이 그 고정점이다.
        import inspect
        params = list(inspect.signature(entitlement_from_addons).parameters)
        self.assertEqual(params, ["addon_licenses"])


class PurchaseStatusMappingTest(unittest.TestCase):
    # Windows.Services.Store.StorePurchaseStatus 정수값
    def test_maps_every_store_status(self):
        self.assertEqual(map_purchase_status(0), PurchaseResult.PURCHASED)
        self.assertEqual(map_purchase_status(1), PurchaseResult.ALREADY_OWNED)
        self.assertEqual(map_purchase_status(2), PurchaseResult.CANCELLED)
        self.assertEqual(map_purchase_status(3), PurchaseResult.NETWORK_ERROR)
        self.assertEqual(map_purchase_status(4), PurchaseResult.FAILED)

    def test_unknown_status_is_failed(self):
        self.assertEqual(map_purchase_status(99), PurchaseResult.FAILED)

    def test_unlock_results(self):
        self.assertTrue(PurchaseResult.PURCHASED.unlocks)
        self.assertTrue(PurchaseResult.ALREADY_OWNED.unlocks)
        self.assertFalse(PurchaseResult.CANCELLED.unlocks)
        self.assertFalse(PurchaseResult.UNAVAILABLE.unlocks)


class LicenseCacheTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "license.json")

    def tearDown(self):
        self.dir.cleanup()

    def test_missing_file_returns_none(self):
        self.assertIsNone(LicenseCache(self.path).load())

    def test_round_trip(self):
        cache = LicenseCache(self.path)
        cache.save(Entitlement(True, "addon"))
        loaded = cache.load()
        self.assertTrue(loaded.is_pro)
        self.assertEqual(loaded.source, "addon")
        self.assertTrue(loaded.from_cache)

    def test_corrupt_file_returns_none(self):
        with open(self.path, "w", encoding="utf-8") as f:
            f.write("{not json")
        self.assertIsNone(LicenseCache(self.path).load())

    def test_unexpected_shape_returns_none(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(["pro"], f)
        self.assertIsNone(LicenseCache(self.path).load())

    def test_save_failure_is_silent(self):
        # 디렉터리 경로에 쓰기 → OSError. 캐시는 부가 기능이라 앱을 멈추면 안 된다
        LicenseCache(self.dir.name).save(Entitlement(True, "addon"))


class ProLicenseServiceTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.cache = LicenseCache(os.path.join(self.dir.name, "license.json"))

    def tearDown(self):
        self.dir.cleanup()

    def test_starts_from_cache_before_store_answers(self):
        self.cache.save(Entitlement(True, "addon"))
        service = ProLicenseService(FakeGateway(), self.cache)
        self.assertTrue(service.current.is_pro)
        self.assertTrue(service.current.from_cache)

    def test_starts_free_without_cache(self):
        self.assertFalse(ProLicenseService(FakeGateway(), self.cache).current.is_pro)

    def test_refresh_reads_store_and_writes_cache(self):
        service = ProLicenseService(FakeGateway(addons=[(PRO_ADDON_TOKEN, True)]), self.cache)
        ent = service.refresh()
        self.assertTrue(ent.is_pro)
        self.assertFalse(ent.from_cache)
        self.assertTrue(self.cache.load().is_pro)

    def test_offline_refresh_keeps_last_known_pro(self):
        self.cache.save(Entitlement(True, "addon"))
        service = ProLicenseService(FakeGateway(fail=True), self.cache)
        ent = service.refresh()
        self.assertTrue(ent.is_pro)
        self.assertTrue(ent.from_cache)

    def test_offline_refresh_without_cache_is_free(self):
        service = ProLicenseService(FakeGateway(fail=True), self.cache)
        self.assertFalse(service.refresh().is_pro)

    def test_store_saying_free_downgrades_cached_pro(self):
        # 환불 등으로 애드온이 사라졌으면 온라인 응답을 믿는다
        self.cache.save(Entitlement(True, "addon"))
        service = ProLicenseService(FakeGateway(addons=[]), self.cache)
        self.assertFalse(service.refresh().is_pro)
        self.assertFalse(self.cache.load().is_pro)

    def test_purchase_success_unlocks_and_caches(self):
        gateway = FakeGateway()
        service = ProLicenseService(gateway, self.cache)
        result = service.purchase()
        self.assertEqual(result, PurchaseResult.PURCHASED)
        self.assertTrue(service.current.is_pro)
        self.assertTrue(self.cache.load().is_pro)

    def test_already_owned_counts_as_restore(self):
        service = ProLicenseService(FakeGateway(purchase_result=PurchaseResult.ALREADY_OWNED), self.cache)
        self.assertEqual(service.purchase(), PurchaseResult.ALREADY_OWNED)
        self.assertTrue(service.current.is_pro)

    def test_purchase_trusts_store_result_even_if_license_lags(self):
        # 결제 직후 라이선스 조회가 아직 옛 값을 줄 수 있다 — 구매 성공 응답이 우선
        gateway = FakeGateway()
        gateway.purchase = lambda: PurchaseResult.PURCHASED
        service = ProLicenseService(gateway, self.cache)
        service.purchase()
        self.assertTrue(service.current.is_pro)

    def test_cancelled_purchase_stays_free(self):
        service = ProLicenseService(FakeGateway(purchase_result=PurchaseResult.CANCELLED), self.cache)
        self.assertEqual(service.purchase(), PurchaseResult.CANCELLED)
        self.assertFalse(service.current.is_pro)

    def test_purchase_exception_is_failed(self):
        gateway = FakeGateway()

        def boom():
            raise StoreUnavailable("x")

        gateway.purchase = boom
        service = ProLicenseService(gateway, self.cache)
        self.assertEqual(service.purchase(), PurchaseResult.FAILED)

    def test_restore_reads_store(self):
        gateway = FakeGateway(addons=[])
        service = ProLicenseService(gateway, self.cache)
        gateway.addons = [(PRO_ADDON_TOKEN, True)]
        self.assertTrue(service.restore().is_pro)
        self.assertEqual(gateway.purchase_calls, 0)

    def test_price_returns_none_when_offline(self):
        self.assertIsNone(ProLicenseService(FakeGateway(fail=True), self.cache).price())

    def test_price_from_store(self):
        self.assertEqual(ProLicenseService(FakeGateway(), self.cache).price(), "$2.99")

    def test_developer_gateway_source_is_reported(self):
        gateway = FakeGateway(addons=[(PRO_ADDON_TOKEN, True)])
        gateway.developer = True
        service = ProLicenseService(gateway, self.cache)
        self.assertEqual(service.refresh().source, "developer")

    def test_offline_refresh_keeps_in_memory_pro_when_cache_write_failed(self):
        # Codex 지적: 구매 후 캐시 쓰기가 실패한 상태에서 오프라인 복원하면 Pro 가 풀리면 안 된다
        class BrokenCache(LicenseCache):
            def save(self, entitlement):
                pass
        cache = BrokenCache(os.path.join(self.dir.name, "missing.json"))
        gateway = FakeGateway()
        service = ProLicenseService(gateway, cache)
        service.purchase()
        gateway.fail = True
        self.assertTrue(service.restore().is_pro)

    def test_finish_purchase_applies_store_result(self):
        # UI 쓰레드에서 결제를 시작하고 결과만 서비스로 넘기는 경로
        service = ProLicenseService(FakeGateway(), self.cache)
        self.assertEqual(service.finish_purchase(PurchaseResult.PURCHASED), PurchaseResult.PURCHASED)
        self.assertTrue(service.current.is_pro)

    def test_finish_purchase_cancelled_stays_free(self):
        service = ProLicenseService(FakeGateway(), self.cache)
        service.finish_purchase(PurchaseResult.CANCELLED)
        self.assertFalse(service.current.is_pro)


if __name__ == "__main__":
    unittest.main()
