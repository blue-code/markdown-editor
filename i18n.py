"""UI 다국어 처리.

한국어 원문 자체를 번역 키로 쓴다. 코드를 읽을 때 화면 문구가 그대로 보이고,
번역이 빠진 문구는 한국어로라도 표시되어 앱이 깨지지 않는다.
언어 전환은 재시작 시 적용한다 — 위젯 전체를 다시 그리는 retranslate 구조보다 단순하고,
설정 화면에서 언어를 자주 바꾸는 사용자는 드물다는 판단.
"""

from translations import TRANSLATIONS

# 메뉴에 표시할 이름은 각 언어의 자기 표기로 둔다 (모르는 언어로 된 메뉴에서도 찾을 수 있게)
SUPPORTED_LANGUAGES = {
    "ko": "한국어",
    "en": "English",
    "zh": "简体中文",
    "ja": "日本語",
}
SOURCE_LANGUAGE = "ko"
# 지원하지 않는 로케일은 영어로 — 스토어 전 세계 판매 기준 가장 넓게 읽히는 언어
FALLBACK_LANGUAGE = "en"

_current_language = SOURCE_LANGUAGE


def resolve_language(saved, system_locale):
    """사용자가 고른 언어 → 시스템 로케일 → 영어 순으로 결정한다.

    zh_TW 같은 번체권도 zh(간체)로 묶는다. 번체 카탈로그가 생기면 여기서 분기할 것.
    """
    if saved in SUPPORTED_LANGUAGES:
        return saved
    prefix = (system_locale or "").replace("-", "_").split("_")[0].lower()
    if prefix in SUPPORTED_LANGUAGES:
        return prefix
    return FALLBACK_LANGUAGE


def set_language(code):
    global _current_language
    if code not in SUPPORTED_LANGUAGES:
        raise ValueError(f"지원하지 않는 언어: {code}")
    _current_language = code


def current_language():
    return _current_language


def tr_for(code, text, **kwargs):
    """현재 언어와 무관하게 특정 언어로 번역. 언어 변경 안내를 새 언어로 보여줄 때 쓴다."""
    translated = TRANSLATIONS.get(code, {}).get(text, text)
    # kwargs 가 없으면 format 을 건너뛴다 — 코드 예시처럼 중괄호가 들어간 원문 보호
    return translated.format(**kwargs) if kwargs else translated


def tr(text, **kwargs):
    return tr_for(_current_language, text, **kwargs)
