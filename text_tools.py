"""문서 정리 도구의 순수 텍스트 변환 (Qt 비의존, 테스트 대상)."""

import re
import unicodedata

_SEPARATOR_CELL = re.compile(r"^\s*:?-{1,}:?\s*$")
_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def display_width(text):
    # 고정폭 글꼴에서 동아시아 전각 문자는 두 칸 — 이걸 안 세면 한글 표가 오히려 삐뚤어진다
    return sum(2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1 for ch in text)


def _backtick_run(text, start):
    end = start
    while end < len(text) and text[end] == "`":
        end += 1
    return end - start


def _matching_run(text, start, length):
    """코드 스팬은 '정확히 같은 길이'의 백틱 묶음으로만 닫힌다 (CommonMark). 못 찾으면 -1."""
    i = start
    while i < len(text):
        if text[i] == "`":
            run = _backtick_run(text, i)
            if run == length:
                return i
            i += run
        else:
            i += 1
    return -1


def _split_cells(body):
    """파이프로 셀을 나눈다. 인라인 코드(`...`) 안의 | 와 홀수 개 백슬래시 뒤의 | 는 글자로 둔다.

    Python-Markdown tables 확장이 미리보기에서 셀을 나누는 방식과 맞춰야 정렬 후 표가 바뀌지 않는다.
    """
    cells, current = [], []
    i, n = 0, len(body)
    while i < n:
        ch = body[i]
        if ch == "\\":
            # 백슬래시와 다음 글자를 한 덩어리로 넘긴다 — \| 는 백슬래시 하나 + 구분자가 된다
            current.append(body[i:i + 2])
            i += 2
            continue
        if ch == "`":
            run = _backtick_run(body, i)
            close = _matching_run(body, i + run, run)
            if close != -1:
                current.append(body[i:close + run])
                i = close + run
                continue
            # 짝이 없는 백틱 묶음은 그냥 글자 — 이 안의 | 는 구분자로 남는다
            current.append(body[i:i + run])
            i += run
            continue
        if ch == "|":
            cells.append("".join(current))
            current = []
            i += 1
            continue
        current.append(ch)
        i += 1
    cells.append("".join(current))
    return cells


def _split_row(line):
    body = line.strip()
    cells = _split_cells(body)
    # 맨 앞/뒤 파이프가 만든 빈 칸은 셀이 아니다
    if body.startswith("|"):
        cells = cells[1:]
    if body.endswith("|") and len(body) > 1 and cells and cells[-1] == "":
        cells = cells[:-1]
    return [cell.strip() for cell in cells]


def _indent(line):
    return line[:len(line) - len(line.lstrip(" \t"))]


def _indent_width(line):
    return len(_indent(line).expandtabs(4))


def _is_row(line):
    # 네 칸 이상 들여쓴 줄은 들여쓰기 코드 블록 — 표로 보지 않는다
    return line.strip().startswith("|") and _indent_width(line) < 4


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
    prefix = _indent(lines[0])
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
    # 목록 안의 표는 들여쓰기를 지켜야 목록 밖으로 빠지지 않는다
    return [prefix + line for line in out]


def format_markdown_tables(text):
    """문서 안의 파이프 표를 열 너비에 맞춰 정렬한다. 코드 블록 안은 건드리지 않는다."""
    newline = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(newline)
    result = []
    fence = None  # 열린 코드 펜스 (문자, 길이)
    i = 0
    while i < len(lines):
        line = lines[i]
        match = _FENCE.match(line)
        if fence is None and match:
            # 백틱 펜스의 정보 문자열에는 백틱이 올 수 없다 (CommonMark)
            if not (match.group(1)[0] == "`" and "`" in match.group(2)):
                fence = (match.group(1)[0], len(match.group(1)))
            result.append(line)
            i += 1
            continue
        if fence is not None:
            # 같은 문자·같은 길이이고 뒤에 다른 글자가 없어야 닫힌다.
            # CommonMark 는 '이상'이지만 미리보기 렌더러(Python-Markdown fenced_code)는 같은 길이만 닫는다 — 렌더러에 맞춘다
            if match and match.group(1)[0] == fence[0] and len(match.group(1)) == fence[1] and not match.group(2).strip():
                fence = None
            result.append(line)
            i += 1
            continue
        if _is_row(line) and i + 1 < len(lines) and _is_separator(lines[i + 1]):
            end = i + 2
            while end < len(lines) and _is_row(lines[end]) and not _FENCE.match(lines[end]):
                end += 1
            result.extend(_format_table(lines[i:end]))
            i = end
            continue
        result.append(line)
        i += 1
    return newline.join(result)
