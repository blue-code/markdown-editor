import ast
import os
import re
import string
import unittest

import i18n
from translations import TRANSLATIONS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET_LANGUAGES = [code for code in i18n.SUPPORTED_LANGUAGES if code != i18n.SOURCE_LANGUAGE]


def placeholders(text):
    return {name for _, name, _, _ in string.Formatter().parse(text) if name}


def tr_literals(path):
    """소스에서 tr("...") 으로 감싼 원문을 모은다. 카탈로그 누락을 정적으로 잡기 위함."""
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    found = set()
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id == "tr" and node.args
                and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)):
            found.add(node.args[0].value)
    return found


HANGUL = re.compile("[가-힣]")


def module_constants(path):
    """markdown_editor.py 를 import 하지 않고(Qt 의존 회피) 상수 dict/list 를 AST 로 읽는다."""
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    result = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            result[node.targets[0].id] = node.value
    return result


def str_constants(nodes):
    return [n.value for n in nodes if isinstance(n, ast.Constant) and isinstance(n.value, str)]


class ResolveLanguageTest(unittest.TestCase):
    def test_saved_choice_wins_over_system_locale(self):
        self.assertEqual(i18n.resolve_language("ja", "ko_KR"), "ja")

    def test_system_locale_is_used_when_nothing_saved(self):
        self.assertEqual(i18n.resolve_language("", "ko_KR"), "ko")
        self.assertEqual(i18n.resolve_language(None, "zh-CN"), "zh")
        self.assertEqual(i18n.resolve_language("", "ja_JP"), "ja")

    def test_unsupported_locale_falls_back_to_english(self):
        self.assertEqual(i18n.resolve_language("", "de_DE"), "en")
        self.assertEqual(i18n.resolve_language("", ""), "en")

    def test_unknown_saved_value_is_ignored(self):
        self.assertEqual(i18n.resolve_language("xx", "ja_JP"), "ja")


class TrTest(unittest.TestCase):
    def tearDown(self):
        i18n.set_language(i18n.SOURCE_LANGUAGE)

    def test_source_language_returns_original(self):
        i18n.set_language("ko")
        self.assertEqual(i18n.tr("파일"), "파일")

    def test_translates_to_current_language(self):
        i18n.set_language("en")
        self.assertEqual(i18n.tr("파일"), "File")

    def test_formats_placeholders_after_translation(self):
        i18n.set_language("en")
        self.assertEqual(i18n.tr("저장됨: {path}", path="a.md"), "Saved: a.md")

    def test_missing_key_falls_back_to_original(self):
        i18n.set_language("en")
        self.assertEqual(i18n.tr("없는 문구"), "없는 문구")

    def test_text_with_braces_is_untouched_without_kwargs(self):
        i18n.set_language("ko")
        self.assertEqual(i18n.tr("{그대로}"), "{그대로}")

    def test_tr_for_does_not_change_current_language(self):
        i18n.set_language("ko")
        self.assertEqual(i18n.tr_for("ja", "파일"), "ファイル")
        self.assertEqual(i18n.current_language(), "ko")

    def test_set_language_rejects_unknown_code(self):
        with self.assertRaises(ValueError):
            i18n.set_language("xx")


class CatalogTest(unittest.TestCase):
    def test_every_ui_string_is_translated_in_all_languages(self):
        used = tr_literals(os.path.join(ROOT, "markdown_editor.py"))
        self.assertGreater(len(used), 100)
        for lang in TARGET_LANGUAGES:
            missing = sorted(used - TRANSLATIONS[lang].keys())
            self.assertEqual(missing, [], f"{lang} 번역 누락")

    def test_pro_ui_strings_are_translated(self):
        # Pro 안내 화면과 기능 라벨은 별도 모듈이라 따로 모은다
        from pro_features import FREE_HIGHLIGHTS, PRO_FEATURES
        used = tr_literals(os.path.join(ROOT, "pro_ui.py"))
        used |= set(PRO_FEATURES.values()) | set(FREE_HIGHLIGHTS)
        for lang in TARGET_LANGUAGES:
            missing = sorted(used - TRANSLATIONS[lang].keys())
            self.assertEqual(missing, [], f"{lang} 번역 누락")

    def test_display_constants_are_translated(self):
        # 예제 이름·이모지 분류·자동완성·스니펫 자리표시는 tr(변수) 로 번역되어 정적 수집에서 빠진다
        consts = module_constants(os.path.join(ROOT, "markdown_editor.py"))
        shown = (str_constants(consts["MERMAID_EXAMPLES"].keys)
                 + str_constants(consts["EXAMPLE_TEMPLATES"].keys)
                 + str_constants(consts["EMOJI_LIST"].keys)
                 + str_constants(consts["AUTOCOMPLETE_ITEMS"].elts)
                 + str_constants(consts["DEFAULT_SNIPPETS"].values))
        korean = {text for text in shown if HANGUL.search(text)}
        for lang in TARGET_LANGUAGES:
            self.assertEqual(sorted(korean - TRANSLATIONS[lang].keys()), [], lang)

    def test_catalogs_share_the_same_keys(self):
        base = TRANSLATIONS["en"].keys()
        for lang in TARGET_LANGUAGES:
            self.assertEqual(set(TRANSLATIONS[lang].keys()), set(base), lang)

    def test_placeholders_match_source(self):
        for lang in TARGET_LANGUAGES:
            for source, translated in TRANSLATIONS[lang].items():
                self.assertEqual(placeholders(source), placeholders(translated),
                                 f"{lang}: {source!r}")

    def test_translations_contain_no_hangul(self):
        for lang in TARGET_LANGUAGES:
            leaked = [k for k, v in TRANSLATIONS[lang].items() if HANGUL.search(v)]
            self.assertEqual(leaked, [], lang)


class EnglishSampleContentTest(unittest.TestCase):
    def setUp(self):
        self.consts = module_constants(os.path.join(ROOT, "markdown_editor.py"))

    def test_every_korean_mermaid_example_has_english_version(self):
        from sample_content_en import MERMAID_EXAMPLES_EN
        node = self.consts["MERMAID_EXAMPLES"]
        korean_keys = {k.value for k, v in zip(node.keys, node.values)
                       if isinstance(v, ast.Constant) and HANGUL.search(v.value)}
        self.assertEqual(sorted(korean_keys - MERMAID_EXAMPLES_EN.keys()), [])
        self.assertLessEqual(set(MERMAID_EXAMPLES_EN), {k.value for k in node.keys})

    def test_every_template_has_english_version(self):
        from sample_content_en import EXAMPLE_TEMPLATES_EN
        keys = set(str_constants(self.consts["EXAMPLE_TEMPLATES"].keys))
        self.assertEqual(set(EXAMPLE_TEMPLATES_EN), keys)

    def test_english_samples_contain_no_hangul(self):
        from sample_content_en import EXAMPLE_TEMPLATES_EN, MERMAID_EXAMPLES_EN
        for key, body in {**MERMAID_EXAMPLES_EN, **EXAMPLE_TEMPLATES_EN}.items():
            self.assertIsNone(HANGUL.search(body), key)
            self.assertTrue(body.strip(), key)


if __name__ == "__main__":
    unittest.main()
