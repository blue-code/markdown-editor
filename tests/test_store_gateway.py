import unittest
from types import SimpleNamespace

from licensing import PRO_ADDON_TOKEN, PurchaseResult
from store_gateway import (
    DeveloperGateway,
    WinRTStoreGateway,
    addon_pairs,
    create_gateway,
    find_pro_product,
)


def lic(token, active):
    return SimpleNamespace(in_app_offer_token=token, is_active=active)


class AddonParsingTest(unittest.TestCase):
    def test_addon_pairs_reads_token_and_state(self):
        licenses = {"9NABC/0010": lic(PRO_ADDON_TOKEN, True), "9NXYZ/0010": lic("other", False)}
        self.assertEqual(sorted(addon_pairs(licenses)), sorted([(PRO_ADDON_TOKEN, True), ("other", False)]))

    def test_find_pro_product_by_token(self):
        pro = SimpleNamespace(in_app_offer_token=PRO_ADDON_TOKEN)
        products = {"9N1": SimpleNamespace(in_app_offer_token="other"), "9N2": pro}
        self.assertIs(find_pro_product(products), pro)

    def test_find_pro_product_missing_before_certification(self):
        self.assertIsNone(find_pro_product({}))


class GatewaySelectionTest(unittest.TestCase):
    def test_packaged_uses_store(self):
        self.assertIsInstance(create_gateway(True, lambda: 0, environ={}), WinRTStoreGateway)

    def test_unpackaged_is_developer_pro(self):
        gateway = create_gateway(False, lambda: 0, environ={})
        self.assertIsInstance(gateway, DeveloperGateway)
        self.assertTrue(gateway.developer)
        self.assertEqual(gateway.addon_licenses(), [(PRO_ADDON_TOKEN, True)])

    def test_env_simulates_free_user(self):
        gateway = create_gateway(False, lambda: 0, environ={"NEBULA_NOTE_LICENSE": "free"})
        self.assertEqual(gateway.addon_licenses(), [])
        self.assertEqual(gateway.purchase(), PurchaseResult.PURCHASED)
        self.assertEqual(gateway.addon_licenses(), [(PRO_ADDON_TOKEN, True)])

    def test_env_does_not_affect_store_build(self):
        # 스토어 설치본에서 환경 변수로 Pro/무료를 바꿀 수 없어야 한다
        gateway = create_gateway(True, lambda: 0, environ={"NEBULA_NOTE_LICENSE": "free"})
        self.assertIsInstance(gateway, WinRTStoreGateway)


if __name__ == "__main__":
    unittest.main()
