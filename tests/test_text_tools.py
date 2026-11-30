import unittest

from text_tools import display_width, format_markdown_tables


class DisplayWidthTest(unittest.TestCase):
    def test_ascii_is_one_column(self):
        self.assertEqual(display_width("abc"), 3)

    def test_cjk_is_two_columns(self):
        # 고정폭 편집기에서 한글·한자·가나는 두 칸을 차지한다
        self.assertEqual(display_width("한글"), 4)
        self.assertEqual(display_width("漢a"), 3)


class FormatTablesTest(unittest.TestCase):
    def test_pads_columns_to_same_width(self):
        src = "| a | bb |\n|---|---|\n| ccc | d |"
        self.assertEqual(format_markdown_tables(src),
                         "| a   | bb  |\n| --- | --- |\n| ccc | d   |")

    def test_keeps_alignment_markers(self):
        src = "|L|C|R|\n|:--|:-:|--:|\n|x|y|z|"
        self.assertEqual(format_markdown_tables(src),
                         "| L   |  C  |   R |\n| :-- | :-: | --: |\n| x   |  y  |   z |")

    def test_wide_characters_align(self):
        src = "| 이름 | x |\n|---|---|\n| a | y |"
        self.assertEqual(format_markdown_tables(src),
                         "| 이름 | x   |\n| ---- | --- |\n| a    | y   |")

    def test_fills_missing_cells(self):
        src = "| a | b |\n|---|---|\n| only |"
        self.assertEqual(format_markdown_tables(src),
                         "| a    | b   |\n| ---- | --- |\n| only |     |")

    def test_leaves_non_table_text_and_code_blocks(self):
        src = "intro\n\n```\n| not | table |\n|---|---|\n```\n\n| a |\n|---|\n| b |\nend"
        out = format_markdown_tables(src)
        self.assertIn("```\n| not | table |\n|---|---|\n```", out)
        self.assertIn("| a   |\n| --- |\n| b   |", out)
        self.assertTrue(out.startswith("intro\n\n"))
        self.assertTrue(out.endswith("\nend"))

    def test_escaped_pipe_stays_in_cell(self):
        src = "| a \\| b | c |\n|---|---|\n| 1 | 2 |"
        self.assertEqual(format_markdown_tables(src).splitlines()[0], "| a \\| b | c   |")

    def test_windows_newlines_are_preserved(self):
        src = "| a | b |\r\n|---|---|\r\n| c | d |"
        self.assertEqual(format_markdown_tables(src),
                         "| a   | b   |\r\n| --- | --- |\r\n| c   | d   |")

    def test_empty_input(self):
        self.assertEqual(format_markdown_tables(""), "")

    def test_no_table_is_unchanged(self):
        src = "just | a pipe\nnothing else"
        self.assertEqual(format_markdown_tables(src), src)

    # ---- Codex 리뷰 지적(2026-11-30) 회귀 테스트 ----
    def test_indented_code_block_is_left_alone(self):
        src = "    | a | b |\n    |---|---|\n    | c | d |"
        self.assertEqual(format_markdown_tables(src), src)

    def test_list_nested_table_keeps_indent(self):
        src = "- item\n  | a | bb |\n  |---|---|\n  | ccc | d |"
        self.assertEqual(format_markdown_tables(src),
                         "- item\n  | a   | bb  |\n  | --- | --- |\n  | ccc | d   |")

    def test_longer_fence_is_not_closed_by_shorter_one(self):
        src = "````md\n```\n| a | b |\n|---|---|\n```\n````"
        self.assertEqual(format_markdown_tables(src), src)

    def test_tilde_fence_inside_backtick_fence(self):
        src = "```\n~~~\n| a | b |\n|---|---|\n```"
        self.assertEqual(format_markdown_tables(src), src)

    def test_pipe_inside_inline_code_stays_in_cell(self):
        src = "| `a|b` | c |\n|---|---|\n| x | y |"
        self.assertEqual(format_markdown_tables(src),
                         "| `a|b` | c   |\n| ----- | --- |\n| x     | y   |")

    def test_double_backslash_before_pipe_splits(self):
        # 백슬래시 두 개 뒤의 | 는 '백슬래시 한 글자 + 구분자'
        src = "| a\\\\| b |\n|---|---|\n| 1 | 2 |"
        self.assertEqual(format_markdown_tables(src).splitlines()[0], "| a\\\\ | b   |")

    # ---- Codex 재점검 지적 ----
    def test_code_span_closes_only_on_equal_backtick_run(self):
        # `a|b`` 는 닫히지 않은 코드 스팬 — | 두 개 모두 구분자라 3열 표다
        src = "| `a|b`` | c |\n|---|---|---|\n| x | y | z |"
        out = format_markdown_tables(src).splitlines()
        self.assertEqual(out[0], "| `a  | b`` | c   |")
        self.assertEqual(len(out[1].split("|")), 5)

    def test_escaped_backtick_does_not_open_code_span(self):
        src = "| \\``a|b`` | c |\n|---|---|---|\n| x | y | z |"
        self.assertEqual(len(format_markdown_tables(src).splitlines()[0].split("|")), 5)

    def test_fence_closes_only_with_same_length(self):
        # Python-Markdown fenced_code 는 여는 펜스와 같은 길이로만 닫는다
        src = "```\nx\n````\n| a | b |\n|---|---|\n| c | d |\n```"
        self.assertEqual(format_markdown_tables(src), src)


if __name__ == "__main__":
    unittest.main()
