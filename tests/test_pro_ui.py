import os
import tempfile
import threading
import time
import unittest
from types import SimpleNamespace

from PyQt6.QtCore import QCoreApplication

from licensing import PRO_ADDON_TOKEN, Entitlement, LicenseCache, ProLicenseService, PurchaseResult, StoreUnavailable
from pro_ui import LicenseController
from store_gateway import purchase_result_from_operation

_app = QCoreApplication.instance() or QCoreApplication([])


class ThreadRecordingGateway:
    """어느 쓰레드에서 불렸는지 기록하는 스토어 대역."""

    developer = False

    def __init__(self, product="pro", result=PurchaseResult.PURCHASED, find_error=False):
        self.product, self.result, self.find_error = product, result, find_error
        self.owned = False
        self.find_thread = self.begin_thread = None

    def addon_licenses(self):
        return [(PRO_ADDON_TOKEN, True)] if self.owned else []

    def price(self):
        return "$2.99"

    def find_pro_product(self):
        self.find_thread = threading.current_thread()
        if self.find_error:
            raise StoreUnavailable("offline")
        return self.product

    def begin_purchase(self, product, on_result):
        self.begin_thread = threading.current_thread()
        if self.result.unlocks:
            self.owned = True
        # 실제 WinRT 완료 콜백처럼 다른 쓰레드에서 결과를 돌려준다
        threading.Thread(target=on_result, args=(self.result,)).start()


class EntitlementChangeTest(unittest.TestCase):
    def test_cache_to_live_with_same_result_is_not_a_change(self):
        # 시작 시 캐시 Pro → 스토어 확인 Pro 는 '변경'이 아니다 (매 실행 감사 메시지가 뜨던 문제)
        self.assertFalse(LicenseController._changed(
            Entitlement(True, "addon", from_cache=True), Entitlement(True, "addon")))

    def test_free_to_pro_is_a_change(self):
        self.assertTrue(LicenseController._changed(Entitlement(False, "free"), Entitlement(True, "addon")))

    def test_pro_to_free_is_a_change(self):
        self.assertTrue(LicenseController._changed(Entitlement(True, "addon"), Entitlement(False, "free")))



class PurchaseThreadingTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.cache = LicenseCache(os.path.join(self.dir.name, "license.json"))
        self.results = []

    def tearDown(self):
        self.dir.cleanup()

    def run_purchase(self, gateway):
        controller = LicenseController(ProLicenseService(gateway, self.cache))
        controller.purchase_finished.connect(self.results.append)
        controller.purchase_async()
        deadline = time.time() + 5
        while not self.results and time.time() < deadline:
            _app.processEvents()
            time.sleep(0.01)
        controller.shutdown()
        return controller

    def test_purchase_starts_on_ui_thread_and_lookup_runs_off_it(self):
        # Codex 지적(High): RequestPurchaseAsync 는 UI 쓰레드에서 불러야 한다
        gateway = ThreadRecordingGateway()
        controller = self.run_purchase(gateway)
        self.assertEqual(self.results, [PurchaseResult.PURCHASED])
        self.assertIs(gateway.begin_thread, threading.main_thread())
        self.assertIsNot(gateway.find_thread, threading.main_thread())
        self.assertTrue(controller.is_pro)

    def test_missing_product_reports_unavailable(self):
        gateway = ThreadRecordingGateway(product=None)
        self.run_purchase(gateway)
        self.assertEqual(self.results, [PurchaseResult.UNAVAILABLE])
        self.assertIsNone(gateway.begin_thread)

    def test_offline_lookup_reports_failed(self):
        self.run_purchase(ThreadRecordingGateway(find_error=True))
        self.assertEqual(self.results, [PurchaseResult.FAILED])

    def test_cancelled_purchase_stays_free(self):
        controller = self.run_purchase(ThreadRecordingGateway(result=PurchaseResult.CANCELLED))
        self.assertEqual(self.results, [PurchaseResult.CANCELLED])
        self.assertFalse(controller.is_pro)

    def test_worker_is_daemon_so_exit_never_waits(self):
        controller = LicenseController(ProLicenseService(ThreadRecordingGateway(), self.cache))
        self.assertTrue(controller._worker.daemon)
        controller.shutdown()


class PurchaseOperationMappingTest(unittest.TestCase):
    def op(self, status_code):
        return SimpleNamespace(get_results=lambda: SimpleNamespace(status=status_code))

    def test_completed_operation_maps_store_status(self):
        self.assertEqual(purchase_result_from_operation(self.op(0), 1), PurchaseResult.PURCHASED)
        self.assertEqual(purchase_result_from_operation(self.op(2), 1), PurchaseResult.CANCELLED)

    def test_error_or_cancelled_operation_is_failed(self):
        self.assertEqual(purchase_result_from_operation(self.op(0), 3), PurchaseResult.FAILED)
        self.assertEqual(purchase_result_from_operation(self.op(0), 2), PurchaseResult.FAILED)

    def test_get_results_exception_is_failed(self):
        def boom():
            raise OSError("hresult")
        self.assertEqual(purchase_result_from_operation(SimpleNamespace(get_results=boom), 1), PurchaseResult.FAILED)


if __name__ == "__main__":
    unittest.main()
