import unittest

from licensing import Entitlement
from pro_ui import LicenseController


class EntitlementChangeTest(unittest.TestCase):
    def test_cache_to_live_with_same_result_is_not_a_change(self):
        # 시작 시 캐시 Pro → 스토어 확인 Pro 는 '변경'이 아니다 (매 실행 감사 메시지가 뜨던 문제)
        self.assertFalse(LicenseController._changed(
            Entitlement(True, "addon", from_cache=True), Entitlement(True, "addon")))

    def test_free_to_pro_is_a_change(self):
        self.assertTrue(LicenseController._changed(Entitlement(False, "free"), Entitlement(True, "addon")))

    def test_pro_to_free_is_a_change(self):
        self.assertTrue(LicenseController._changed(Entitlement(True, "addon"), Entitlement(False, "free")))


if __name__ == "__main__":
    unittest.main()
