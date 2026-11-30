"""문서 정리 도구의 순수 텍스트 변환 (Qt 비의존, 테스트 대상)."""

import re
import unicodedata

_SEPARATOR_CELL = re.compile(r"^\s*:?-{1,}:?\s*$")
_FENCE = re.compile(r"^\s*(```|~~~)")


def display_width(text):
    # 고정폭 글꼴에서 동아시아 전각 문자는 두 칸 — 이걸 안 세면 한글 표가 오히려 삐뚤어진다
    return sum(2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1 for ch in text)


def _split_row(line):
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    # \| 는 셀 안의 글자 — 나누지 않는다
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", body)]


def _is_row(line):
    return "|" in line and line.strip().startswith("|")


def _is_separator(line):
    cells = _split_row(line)
    return _is_row(line) and all(_SEPARATOR_CELL.match(c) for c in cells)


def _alignment(cell):
    cell = cell.strip()
    left, right = cell.startswith(":"), cell.endswith(":")
    if left and right:
        return "center"
    if right:
        return "right"
    if left:
        return "left"
    return None


def _pad(text, width, align):
    gap = width - display_width(text)
    if align == "right":
        return " " * gap + text
    if align == "center":
        left = gap // 2
        return " " * left + text + " " * (gap - left)
    return text + " " * gap


def _separator(width, align):
    if align == "center":
        return ":" + "-" * (width - 2) + ":"
    if align == "right":
        return "-" * (width - 1) + ":"
    if align == "left":
        return ":" + "-" * (width - 1)
    return "-" * width


def _format_table(lines):
    header = _split_row(lines[0])
    aligns = [_alignment(c) for c in _split_row(lines[1])]
    body = [_split_row(line) for line in lines[2:]]
    columns = max(len(header), len(aligns), *(len(r) for r in body)) if body else max(len(header), len(aligns))
    rows = [r + [""] * (columns - len(r)) for r in [header] + body]
    aligns += [None] * (columns - len(aligns))
    # 구분선 '---' 최소 3칸 확보
    widths = [max(3, *(display_width(r[i]) for r in rows)) for i in range(columns)]

    def render(cells):
        return "| " + " | ".join(_pad(c, widths[i], aligns[i]) for i, c in enumerate(cells)) + " |"

    out = [render(rows[0]), "| " + " | ".join(_separator(widths[i], aligns[i]) for i in range(columns)) + " |"]
    out += [render(r) for r in rows[1:]]
    return out


def format_markdown_tables(text):
    """문서 안의 파이프 표를 열 너비에 맞춰 정렬한다. 코드 블록 안은 건드리지 않는다."""
    newline = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(newline)
    result = []
    in_code = False
    i = 0
    while i < len(lines):
        line = lines[i]
        if _FENCE.match(line):
            in_code = not in_code
            result.append(line)
            i += 1
            continue
        if not in_code and _is_row(line) and i + 1 < len(lines) and _is_separator(lines[i + 1]):
            end = i + 2
            while end < len(lines) and _is_row(lines[end]) and not _FENCE.match(lines[end]):
                end += 1
            result.extend(_format_table(lines[i:end]))
            i = end
            continue
        result.append(line)
        i += 1
    return newline.join(result)
