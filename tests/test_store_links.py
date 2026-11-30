import unittest

from store_links import (
    STORE_PRODUCT_ID,
    default_export_name,
    store_review_url,
)


class StoreReviewUrlTest(unittest.TestCase):
    def test_packaged_build_opens_store_review_pane(self):
        url = store_review_url(packaged=True)
        self.assertEqual(url, f"ms-windows-store://review/?ProductId={STORE_PRODUCT_ID}")

    def test_unpackaged_build_falls_back_to_web_listing(self):
        url = store_review_url(packaged=False)
        self.assertTrue(url.startswith("https://apps.microsoft.com/detail/"))
        self.assertIn(STORE_PRODUCT_ID, url)


class DefaultExportNameTest(unittest.TestCase):
    def test_uses_document_name_with_new_extension(self):
        self.assertEqual(default_export_name(r"C:\docs\회의록.md", "pdf"), "회의록.pdf")

    def test_untitled_document_gets_fallback_name(self):
        self.assertEqual(default_export_name(None, "pdf"), "untitled.pdf")
        self.assertEqual(default_export_name("", "html"), "untitled.html")

    def test_only_last_extension_is_replaced(self):
        self.assertEqual(default_export_name("/tmp/notes.v2.markdown", "pdf"), "notes.v2.pdf")

    def test_extension_may_include_leading_dot(self):
        self.assertEqual(default_export_name("a.md", ".pdf"), "a.pdf")


if __name__ == "__main__":
    unittest.main()
