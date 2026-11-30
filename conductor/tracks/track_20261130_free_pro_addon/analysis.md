[Document Path]
\conductor\tracks\track_20261130_free_pro_addon\analysis.md

---
트랙ID: track_20261130_free_pro_addon
문서경로: \conductor\tracks\track_20261130_free_pro_addon\analysis.md
프로젝트명: Nebula Note (markdown-editor)
작업일시: 2026-11-30
작성자: Kent
문서유형: Analysis
세션목적: Pro 애드온 구매·복원 구현 방식과 라이선스 판정 규칙 분석
track_status: draft
parent_track: (없음)
depends_on:
  - (없음)
impact_matrix:
  track_20261130_free_pro_addon: High
---

# 분석

## 1. 요구사항

1. 무료/Pro 경계(plan.md 표).
2. StoreContext로 Pro 애드온 구매·복원·상태 확인, 오프라인이면 마지막 판정 유지.
3. ~~앱 라이선스 정식 구매자는 Pro 유지~~ → 조정자 결정으로 폐기. 대신 "앱 라이선스만으로는 Pro가 아니다"를 테스트로 고정.
4. 잠긴 기능을 눌렀을 때만 뜨는 짧은 업그레이드 화면.
5. Partner Center 초안(제출은 오너).

## 2. 제약 사항

- 앱은 PyQt6 + PyInstaller → MSIX(Desktop Bridge, runFullTrust). WinRT를 쓰려면 Python 바인딩이 필요하다.
- 데스크톱 앱은 StoreContext를 창 핸들로 초기화(IInitializeWithWindow)해야 결제 창이 뜬다.
- Store 호출은 비동기이고 수 초 걸릴 수 있다 → UI 쓰레드에서 기다리면 안 된다.
- macOS 빌드와 NSIS 설치본에는 Store가 없다.

## 3. 기존 구조 분석

- `markdown_editor.py` 하나에 UI가 몰려 있다(약 4,000줄). 라이선스 로직을 여기에 넣으면 테스트할 수 없다.
- 1.3.0의 7일 체험은 Partner Center 설정만으로 동작했고 앱 코드에는 라이선스 처리가 없었다.
- 참고 구현 StitchScope(C#/WPF): `ProLicenses.cs`에서 패키지 ID 유무로 Store/개발 구현을 고르고, `GetAppLicenseAsync().AddOnLicenses`에서 InAppOfferToken으로 판정, `GetAssociatedStoreProductsAsync(["Durable"])`에서 상품을 찾아 `RequestPurchaseAsync`. 같은 구조를 따랐다.

## 4. 대안 비교

| 안 | 내용 | 장점 | 단점 |
|---|---|---|---|
| A. pywinrt (`winrt-Windows.Services.Store`) | Python에서 WinRT 직접 호출 | 의존성 4개(작음), PyInstaller 훅 내장, `initialize_with_window` 제공 | 비동기 → 쓰레드 브리지 필요 |
| B. C# 헬퍼 exe를 패키지에 동봉 | 구매만 별도 프로세스 | WinRT 공식 경로 | 빌드 체인 2개, 창 소유 관계 복잡 |
| C. PowerShell로 WinRT 호출 | 설치 없이 | 의존성 없음 | 결제 창 소유 창 지정 불가, 느림 |

## 5. 선택 이유

A안. 패키지 밖 실행(쓰레드 + `asyncio.run`)에서 `get_app_license_async`, `get_associated_store_products_async`가 정상 호출되는 것을 확인했다. PyInstaller 빌드에 `winrt\windows\services\store\_table.pywinrt`가 포함되는 것도 확인했다(`dist\Nebula Note\_internal\winrt\...`).

판정 규칙은 "Pro 애드온 라이선스가 활성이면 Pro" 하나다. 같은 확인에서 **패키지 밖에서도 앱 라이선스가 `is_active=True, is_trial=False`로 돌아왔다.** 앱 라이선스 기반 규칙이 위험하다는 증거라 판정 함수의 입력에서 앱 라이선스를 아예 뺐다(`entitlement_from_addons(addon_licenses)`).

## 6. 기술적 리스크

| 리스크 | 대응 |
|---|---|
| 결제 직후 라이선스 조회가 옛 값을 줄 수 있음 | 구매 성공 응답(Succeeded/AlreadyPurchased)을 우선 믿고 Pro로 캐시 |
| Store 서비스 멈춤 | 조회 15초 타임아웃 → 캐시로 폴백. 결제 창은 사용자가 닫을 때까지 기다림(타임아웃 없음) |
| 로컬 캐시 파일을 고쳐 Pro 열기 | 수용. $3 앱에 서버 검증 비용이 더 크다. 온라인이면 Store 응답으로 덮어쓴다 |
| 개발 실행의 흉내 구매가 같은 PC 스토어 설치본에 섞임 | 홈 dotfile은 MSIX가 가상화하지 않으므로 개발 실행은 `~/.markdownpro_license_dev.json`을 따로 쓴다 |
| 실제 Store 구매 흐름 미검증 | 애드온 인증 후 패키지 플라이트로 확인(implementation.md 순서 참고) |
