"""스토어 연결·내보내기 파일명 헬퍼.

UI 슬롯에서 분리해 둔 순수 함수들 — Qt 없이 테스트할 수 있게 유지한다.
"""

import ntpath

# Partner Center 의 공개 Store ID (스토어 URL 에 그대로 노출되는 값이라 비밀 아님)
STORE_PRODUCT_ID = "9MV861N790ZF"


def store_review_url(packaged):
    """평가 화면 주소.

    스토어 설치본은 평가 창을 바로 띄우는 프로토콜 링크를 쓴다.
    일반 exe/소스 실행은 구매 이력이 없어 평가 창이 막히므로 웹 목록으로 보낸다.
    """
    if packaged:
        return f"ms-windows-store://review/?ProductId={STORE_PRODUCT_ID}"
    return f"https://apps.microsoft.com/detail/{STORE_PRODUCT_ID}"


def default_export_name(current_file, extension):
    """내보내기 대화상자에 미리 채울 파일명. 저장 전 문서는 untitled 로 둔다."""
    extension = extension.lstrip(".")
    if not current_file:
        return f"untitled.{extension}"
    # ntpath 는 / 와 \\ 를 모두 구분자로 처리해 OS 와 무관하게 동작한다
    stem = ntpath.splitext(ntpath.basename(current_file))[0]
    return f"{stem}.{extension}"
