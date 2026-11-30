import unittest

from pro_features import FREE_HIGHLIGHTS, PRO_FEATURES, is_locked, pro_label


class ProFeatureTableTest(unittest.TestCase):
    def test_core_writing_stays_free(self):
        # 무료로 핵심 가치를 맛봐야 한다 — 편집·미리보기·머메이드·HTML 내보내기는 잠그지 않는다
        for key in ("edit", "preview", "mermaid_preview", "mermaid_viewer", "export_html", "backup"):
            self.assertNotIn(key, PRO_FEATURES)
            self.assertFalse(is_locked(key, is_pro=False))

    def test_output_and_productivity_features_are_pro(self):
        for key in ("export_pdf", "print", "mermaid_image_export", "focus_mode",
                    "custom_css", "snippet_manager", "word_goal", "text_tools"):
            self.assertIn(key, PRO_FEATURES)
            self.assertTrue(is_locked(key, is_pro=False))
            self.assertFalse(is_locked(key, is_pro=True))

    def test_every_pro_feature_has_a_label(self):
        for key, label in PRO_FEATURES.items():
            self.assertTrue(label.strip(), key)

    def test_free_highlights_are_listed(self):
        self.assertGreaterEqual(len(FREE_HIGHLIGHTS), 3)

    def test_pro_label_marks_only_when_locked(self):
        self.assertEqual(pro_label("PDF...", "export_pdf", is_pro=False), "PDF...  (Pro)")
        self.assertEqual(pro_label("PDF...", "export_pdf", is_pro=True), "PDF...")
        self.assertEqual(pro_label("HTML", "export_html", is_pro=False), "HTML")


if __name__ == "__main__":
    unittest.main()
