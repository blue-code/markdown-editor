"""무료 / Pro 기능 경계.

기준: 쓰고 보는 일(편집·실시간 미리보기·머메이드 렌더·HTML 내보내기·백업)은 무료로 남겨
앱의 핵심 가치를 그대로 맛보게 한다. 결과물을 밖으로 내보내는 고품질 출력(PDF·인쇄·다이어그램 이미지)과
매일 쓰는 사람에게만 의미 있는 생산성 도구를 Pro 로 묶는다.
데이터 보호 기능(자동 저장·백업·드래프트 복구)은 어떤 경우에도 잠그지 않는다.

라벨은 한국어 원문이고, 화면에서는 tr() 로 번역한다(translations.py 에 행이 있어야 함).
"""

PRO_FEATURES = {
    "export_pdf": "원클릭 PDF 내보내기",
    "print": "인쇄 / 인쇄 미리보기",
    "mermaid_image_export": "Mermaid 다이어그램 SVG·PNG 저장",
    "focus_mode": "포커스 모드",
    "custom_css": "커스텀 CSS 미리보기 테마",
    "snippet_manager": "나만의 스니펫 관리",
    "word_goal": "단어 목표",
    "text_tools": "문서 정리 도구 (표 정렬·줄 정렬·빈 줄 제거)",
}

# 업그레이드 화면에서 "무료로 계속 쓸 수 있는 것"으로 보여 줄 항목
FREE_HIGHLIGHTS = (
    "편집 · 실시간 미리보기",
    "Mermaid 다이어그램 · 수식 렌더링",
    "HTML 내보내기",
    "자동 저장 · 백업",
)

PRO_SUFFIX = "  (Pro)"


def is_locked(feature, is_pro):
    return feature in PRO_FEATURES and not is_pro


def pro_label(text, feature, is_pro):
    """잠긴 메뉴 항목 뒤에 (Pro) 를 붙인다. 아이콘 대신 글자로 — 4개 언어 모두 그대로 읽힌다."""
    return text + PRO_SUFFIX if is_locked(feature, is_pro) else text
