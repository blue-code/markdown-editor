[Document Path]
\conductor\tracks\track_20261130_free_pro_addon\implementation.md

---
트랙ID: track_20261130_free_pro_addon
문서경로: \conductor\tracks\track_20261130_free_pro_addon\implementation.md
프로젝트명: Nebula Note (markdown-editor)
작업일시: 2026-11-30
작성자: Kent
문서유형: Implementation
세션목적: 무료 + Pro 애드온 구현, 검증, Partner Center 초안 기록
track_status: draft
parent_track: (없음)
depends_on:
  - (없음)
impact_matrix:
  track_20261130_free_pro_addon: High
---

# 무료 + Pro 구현

## 1. 구현 전략

판정·캐시·구매 규칙은 Qt와 Store에 의존하지 않는 순수 모듈(`licensing.py`)에 두고 TDD로 먼저 고정했다. Store 호출은 얇은 게이트웨이(`store_gateway.py`)에 가두고, UI는 워커 쓰레드 브리지(`pro_ui.py`)를 통해서만 쓴다. 잠금은 각 기능 메서드 맨 앞에서 걸어 메뉴·툴바·단축키·머메이드 뷰어 버튼 어느 경로로 들어와도 같은 화면으로 모인다.

브랜치: `feat/free-pro-addon` (main은 건드리지 않음)
- `e151b8d` 1.3.0 제출본 기준 커밋(작업 트리에만 있던 1.3.0 소스를 그대로 묶음)
- `92792f1` 무료 + Pro 전환 — 1.4.0
- `0745551` 표 정렬 실제 구현, 매 실행 감사 메시지 버그 수정
- `24e855b` Codex 1차 지적 6건 반영(결제 UI 쓰레드 시작 등)
- `43c5255` Codex 재점검 지적 반영(코드 스팬·펜스 판정)
- `a7a7d79` 버전 1.4.1 — 수정 후 같은 1.4.0 으로 다시 올리면 Partner Center 가 '같은 전체 이름, 다른 내용'으로 거부해 패치 버전을 올렸다

## 2. 아키텍처

```
MarkdownEditor ──require_pro(feature)──▶ ProUpgradeDialog ──purchase/restore──┐
     │  (잠긴 메뉴에 "(Pro)" 표시)                                           ▼
     └── LicenseController (QObject, 단일 워커 쓰레드, 시그널로 결과 반환)
                └── ProLicenseService (licensing.py: 판정·캐시·구매)
                       ├── LicenseCache  ~/.markdownpro_license.json (개발 실행은 _dev)
                       └── Gateway
                            ├── WinRTStoreGateway  (MSIX 설치본, Windows.Services.Store)
                            └── DeveloperGateway   (패키지 밖: 기본 Pro, NEBULA_NOTE_LICENSE=free 면 무료 흉내)
```

## 3. 컴포넌트 설계

| 파일 | 역할 |
|---|---|
| `licensing.py` | `PRO_ADDON_TOKEN="nebulanote_pro"`, `Entitlement`, `entitlement_from_addons`, `PurchaseResult`(+StorePurchaseStatus 매핑), `LicenseCache`, `ProLicenseService` |
| `store_gateway.py` | `WinRTStoreGateway`(get_app_license_async / get_associated_store_products_async(["Durable"]) / request_purchase_async, `initialize_with_window`), `DeveloperGateway`, `create_gateway` |
| `pro_features.py` | 무료/Pro 경계 표(`PRO_FEATURES`, `FREE_HIGHLIGHTS`), `is_locked`, `pro_label` |
| `pro_ui.py` | `LicenseController`, `ProUpgradeDialog`, `source_text` |
| `text_tools.py` | `format_markdown_tables` — 전각 폭, 정렬 표시, 빠진 셀, 코드 블록 제외, CRLF 유지 |
| `markdown_editor.py` | `require_pro`, `_register_pro_action`, `on_entitlement_changed`, `show_pro`, `restore_purchase`, 기능별 게이트, 도움말 메뉴 `💎 Nebula Note Pro...`·`구매 복원`, 정보 창에 라이선스 상태 |
| `translations.py` | 새 문구 33행(ko/en/zh/ja) |
| `requirements.txt` | `winrt-runtime`, `winrt-Windows.Foundation(.Collections)`, `winrt-Windows.Services.Store` (win32 한정) |
| `app_version.py` | 1.3.0 → **1.4.1** (기능 추가 1.4.0 + 리뷰 수정 패치) |
| `docs\store\pro-300.png` | 애드온 목록 아이콘 300×300 |

## 4. 데이터 흐름

1. 시작: 캐시 판정으로 즉시 그린다 → 1.5초 뒤 워커에서 Store 조회 → Pro 여부·근거가 바뀌었을 때만 `entitlement_changed`.
2. 잠긴 기능 클릭 → `require_pro` → 업그레이드 화면(가격은 워커에서 받아 버튼에 표시).
3. `Pro 잠금 해제` → 워커에서 상품 조회 → **UI 쓰레드에서** `request_purchase_async` 시작(API 계약) → WinRT 완료 콜백이 시그널을 emit → 워커에서 판정 반영 → 성공이면 화면이 닫히고 원래 동작이 이어진다.
4. `구매 복원` → 라이선스 재조회(Durable은 계정에 묶여 있어 재조회로 충분).
5. 오프라인/타임아웃 → `StoreUnavailable` → 마지막 캐시 판정 유지(없으면 무료).

## 5. 예외 처리

| 상황 | 처리 |
|---|---|
| Store 조회 실패·타임아웃(15초) | 캐시 판정 유지 |
| 애드온 미인증·판매 지역 아님 | `UNAVAILABLE` → "지금은 Pro 를 구매할 수 없습니다…" |
| 결제 취소 | 안내 없이 버튼만 다시 활성화 |
| 네트워크·서버 오류 | "구매를 완료하지 못했습니다…" |
| 결제 직후 라이선스 지연 | 구매 성공 응답을 믿고 Pro 캐시 |
| 환불(애드온 비활성) | 온라인 조회 시 무료로 내려가고 캐시도 갱신 |
| 결제 창이 떠 있는 동안 닫기 | busy 동안 닫기·Esc 무시 |
| 포커스 모드 | 켜는 쪽만 잠금, 나가기(Esc·F11)는 항상 가능 |
| 이전에 설정한 커스텀 CSS·단어 목표 | 무료면 적용하지 않고, Pro가 되면 다시 적용 |

## 6. 테스트 전략

### 단위 테스트 (`python -m unittest discover -s tests`)

- 전체 **119건 통과** (기존 44 + 신규 75).
- `test_licensing.py` 28건: 애드온 판정 5(앱 라이선스만으로 Pro 불가를 시그니처로 고정), 결제 상태 매핑 3, 캐시 5, 서비스 15(캐시 시작·오프라인 유지·온라인 다운그레이드·구매 성공/이미 보유/지연/취소/예외·복원·가격·개발 근거).
- `test_licensing.py`에 Codex 회귀 3건(캐시 쓰기 실패 후 오프라인 유지, finish_purchase 2) 추가 → 31건.
- `test_pro_ui.py` 11건: 구매 시작은 메인 쓰레드·상품 조회는 워커임을 고정, 상품 없음/오프라인/취소, 데몬 워커, 완료 상태 매핑 3.
- `test_store_gateway.py` 7건, `test_pro_features.py` 5건, `test_text_tools.py` 20건(들여쓰기·펜스·인라인 코드·백슬래시 회귀 포함), `test_i18n.py`에 Pro 문구 번역 누락 검사 1건.

### UI 실행 확인 (실제 앱 창, 임시 홈 디렉터리로 실행해 오너 설정 미오염)

`NEBULA_NOTE_LICENSE=free`로 무료 사용자를 재현해 다음을 확인했다.

| 단계 | 결과 | 스크린숏 |
|---|---|---|
| 무료 상태 메인 창 | 정상, 팝업 없음 | `screenshots\ko_01_main_free.png`, `en_01_main_free.png` |
| 도구 메뉴 | 잠긴 항목에 "(Pro)" | `screenshots\ko_02_tools_menu_free.png` |
| 잠긴 기능(빈 줄 제거) 클릭 | 업그레이드 화면, 가격 버튼 | `screenshots\ko_03_upgrade_dialog.png`, `en_03_upgrade_dialog.png` |
| 구매 → 원래 동작 이어짐 | 빈 줄 제거됨, 상태 표시줄 감사 메시지 | `screenshots\ko_04_main_pro.png` |
| 구매 후 메뉴 | "(Pro)" 사라짐 | `screenshots\ko_05_tools_menu_pro.png` |
| Pro 상태 화면 | "라이선스: Pro (평생 이용권)" | `screenshots\ko_06_pro_status.png` |
| 표 정렬 | 한글 폭 맞춤, Ctrl+Z 복원 | `screenshots\ko_07_table_before.png`, `ko_08_table_after.png` |

UI 점검에서 고친 것: 영어 화면에서 가격이 도착한 뒤 구매 버튼 글자가 잘리던 문제(버튼 최소 폭 재계산).

### 빌드

`build_msix.ps1` → `dist\NebulaNote-1.4.1-x64.msix` (168.9MB, 매니페스트 Version 1.4.1.0). 번들에 `winrt\windows\services\store\_table.pywinrt` 포함 확인. Partner Center 업로드 후 "Validated".

### 남은 검증

- 실제 Store 결제 흐름(가격 표시, 결제 창, 구매 후 이어짐, 재실행 시 Pro 유지, 다른 PC 복원): 애드온 인증 후 패키지 플라이트에서 확인.

## 7. 개선 포인트

- Pro 가격 실험(StitchScope는 $6.99 → $9.99 실험 중). 설치 데이터가 쌓이면 판단.
- 업그레이드 화면 노출·구매 전환 측정 수단이 없다(사용 통계를 수집하지 않는 정책). Partner Center 애드온 획득 보고서로만 본다.

---

## Partner Center 기록 (2026-11-30)

### 유료 구매 재확인 (Free 전환 조건)

- 11:4x, 15:0x 두 번 확인: 앱 획득 보고서 최근 1개월 페이지 조회 149, 설치 0, 획득·총매출 "No data". 1.2.0이 11/18 이전에 출시됐으므로 이 기간이 공개 기간 전체를 덮는다. → Free 전환 진행.

### Pro 애드온 (초안 완료, 미제출)

- 제품 ID `nebulanote_pro`, **Store ID `9P19TZGZQQ96`**, 지속형(Durable), 수명 Forever, 콘텐츠 유형 Electronic software download, 개인 정보 수집 없음.
- 가격: Default 시장 그룹(240개 시장) **USD 2.99** — 현재 앱 가격과 같게 둠. 표시: 앱 목록에 표시, 구매 가능.
- 목록: 영어·한국어·일본어·중국어(Chinese (China), zh-cn — 앱 목록과 같은 언어 코드) 4개 — 제목 `Nebula Note Pro`, 설명(200자 이내), 아이콘 `docs\store\pro-300.png`.
- 제출 1(Submission 1) 모든 섹션 Complete. 증빙 `screenshots\pc_02_addon_submission_ready.png`.

### 앱 제출 3 (초안 완료, 미제출)

- 패키지: `NebulaNote-1.4.1-x64.msix` Validated (이전 패키지는 저장 시 자동 제거).
- 가격 및 가용성: 기본 가격 **0(Free)**, 무료 체험 **No free trial**. 시장 그룹은 Default 하나라 시장별 가격 재정의 없음.
- 스토어 목록 4개 언어: 설명 첫 문장에 "무료", PDF·인쇄·SVG/PNG·포커스 모드에 Pro 표시, "7일 체험" 문구를 "무료 + Pro" 단락으로 교체, 새 기능 안내, 기능 목록 6개, 짧은 설명 수정. 저장 후 다시 열어 모든 필드 일치 확인.
  - 변경 전 원문 백업: `listing_1.3.0_live_backup.json` / 변경 후: `listing_1.4.0_free_pro.json`

### 패키지 플라이트 (초안 완료, 미제출)

- 이름 `Pro purchase test 1.4.0`, 제출 ID `1152921505702545990`, 대상 그룹 `Sukhaverse testers`(기존 그룹 재사용, 새로 만들지 않음).
- 패키지 `NebulaNote-1.4.1-x64.msix` Validated, 상태 Complete. 제출 3과 같은 파일이라 충돌 없음. 플라이트 이름은 처음 만든 대로 '…1.4.0'이지만 표시용이다.
- 순위: 플라이트 2 > 비플라이트 1 — 테스터는 플라이트 패키지를 받는다.
- 중간에 Partner Center 로그인 세션이 만료되어(계정 선택 화면) 아무것도 누르지 않고 멈췄고, 오너 재로그인 후 이어서 완료.
- 증빙 `screenshots\pc_03_flight_ready.png`, `screenshots\pc_04_app_submission3_ready.png`

---

## 심사 순서 (애드온은 앱이 그 애드온을 아는 버전과 함께 심사받아야 한다)

1. **애드온 제출 1** 과 **1.4.1 패키지(플라이트 또는 제출 3)** 를 같은 날 함께 인증에 넣는다. 1.3.0 이하 버전은 `nebulanote_pro`를 모르므로 애드온만 먼저 게시되면 살 곳이 없는 상품이 된다.
2. 권장 순서(비공개 확인 후 공개):
   1. 애드온 제출 1 + 패키지 플라이트 "Pro purchase test 1.4.0" 제출 → 인증 통과.
   2. 테스터 계정으로 플라이트 설치 → 업그레이드 화면 가격 표시, 결제, 구매 후 기능 이어짐, 재실행 후 Pro 유지, `구매 복원` 확인(필요하면 구매 후 환불).
   3. 확인되면 **앱 제출 3**(1.4.1 + Free + 새 목록) 제출.
3. 플라이트를 건너뛰는 경우: 애드온 제출 1과 앱 제출 3을 같이 제출. 앱 인증이 먼저 끝나 애드온이 아직 없으면 앱은 "지금은 Pro 를 구매할 수 없습니다" 안내만 하고 무료 기능은 정상 동작한다.

---

## Codex 점검 기록 (codex-cli 0.172.0, read-only)

| 차수 | 지적 | 심각도 | 처리 |
|---|---|---|---|
| 1차 | `RequestPurchaseAsync`를 워커 쓰레드에서 호출 — 실제 스토어에서 결제 창이 안 뜰 수 있음 | High | 3단계 구매로 분리, 쓰레드 계약 테스트 (`24e855b`) |
| 1차 | 캐시 쓰기 실패 후 오프라인 복원이 메모리 Pro를 지움 | Medium | 오프라인이면 `self.current` 유지 |
| 1차 | `ThreadPoolExecutor` 종료 시 join → 조회 중 종료하면 프로세스 잔존 | Medium | 데몬 워커 쓰레드 |
| 1차 | 표 정렬이 들여쓰기 코드 블록·목록 들여쓰기를 훼손 | Medium | 4칸 이상 들여쓴 줄 제외, 들여쓰기 보존 |
| 1차 | 코드 펜스 종류·길이 미추적 | Medium | 펜스 문자·길이 추적 |
| 1차 | 인라인 코드 안 파이프, 연속 백슬래시 오분리 | Medium | 문자 스캐너로 셀 분리 |
| 2차 | 1~3번 해결, 4~6번 부분 해결. 백틱 묶음 짝 맞춤 회귀 | Medium | 같은 길이 묶음으로만 닫기 (`43c5255`) |
| 2차 | 더 긴 펜스로 닫힘 — 미리보기(Python-Markdown)는 같은 길이만 닫음 | Medium | 같은 길이만 닫기 |
| 2차 | 목록 안 4칸 들여쓴 표는 정렬 안 됨 | Low | **남김** — 원문을 훼손하지 않는 보수적 동작 |
| 3차 | 2차 두 건 해결, 새 문제 없음 | — | — |

Codex 확인 사항: 앱 라이선스(`IsActive && !IsTrial`)로 Pro를 주는 경로 없음, 메뉴·툴바·단축키·머메이드 뷰어 모두 게이트 경유, 저장된 커스텀 CSS·단어 목표도 사용 시점 검사, `operation.completed = 함수` 대입은 올바른 pywinrt 사용법. 실제 Store 결제는 Codex도 실행 검증하지 못했다 — 플라이트에서 확인한다.

---

## 오너 할 일 (정확한 화면·버튼)

1. **유료 판매 최종 확인** — Partner Center → Insights → Acquisitions(제품 `Nebula Note - Markdown Editor`) 및 Payouts의 Earnings에서 11/28 이후 앱 본체 유료 판매가 0건인지 확인. 1건이라도 있으면 4번(앱 제출 3)을 멈춘다.
2. **애드온 제출** — Apps and games → Nebula Note - Markdown Editor → Add-ons → `nebulanote_pro` → Submission 1 → **Submit to the Store**.
3. **플라이트 제출(비공개 확인)** — 앱 Overview → Manage package flights → `Pro purchase test 1.4.0` → **Submit to the Store**. 인증 후 테스터 계정으로 설치해 확인: 잠긴 기능 클릭 → 가격 표시 → 결제 → 기능이 이어짐 → 재실행 후 Pro 유지 → 다른 PC에서 `도움말 > 구매 복원`. (테스트 구매는 필요하면 환불)
4. **앱 제출 3 제출(공개 전환)** — 앱 Overview → Product update (Submission 3) → **Submit for certification**. 내용: 1.4.1 패키지, 가격 Free, 무료 체험 없음, 4개 언어 "무료 + Pro" 목록.
   - 플라이트를 건너뛰려면 2번과 4번을 같은 날 제출한다.
5. **Pro 가격 변경(선택)** — 기본은 $2.99(현재 앱 가격과 같음). 바꾸려면 애드온 Submission 1 → Pricing and availability → Pricing → Retail price에서 등급 선택 → **Save draft**. 이미 게시된 뒤라면 애드온의 새 제출로 변경.

## 작업 표시줄 아이콘 강조색 판 수정 — 1.4.2 (2026-12-02, 브랜치 `fix/taskbar-icon`)

### 원인
매니페스트 `BackgroundColor="transparent"` 에서 셸은 plated 아이콘(`Square44x44Logo.png`)을 사용자 강조색 판 위에 얹는다. 1.4.1 패키지에는 `targetsize-N_altform-unplated` 아이콘도 `resources.pri` 도 없어 작업 표시줄에 빨간 사각 판이 보였다. 한정자 파일은 PRI 로만 찾으므로 둘 다 있어야 한다(WikiLoom 1.0.1 과 같은 처방).

### 변경
- `store_packaging.py`: `Square44x44Logo.targetsize-{16,24,32,48,256}` 마다 plated·`_altform-unplated`·`_altform-lightunplated` 생성. 펜촉 아이콘은 원래 바탕이 없어 세 변형이 같은 그림. `pri-source` 명령으로 Assets 만 담은 PRI 색인 루트를 만든다(`_internal` 의 Qt 번역 폴더가 언어 한정자로 잡히지 않게).
- `msix/priconfig.xml` + `build_msix.ps1`: stage 뒤 `makepri new` 로 `resources.pri` 생성, 없으면 빌드 실패.
- `app_version.py` 1.4.1 → **1.4.2** (패치).

### 검증
- 단위 테스트: 새 테스트 5개 포함 전체 통과.
- `dist\NebulaNote-1.4.2-x64.msix` (매니페스트 1.4.2.0) — 루트에 `resources.pri`, `makepri dump` 결과 Square44x44Logo 아래 TargetSize 16/24/32/48/256 × (기본·UNPLATED·LIGHTUNPLATED) 15개 후보.
- 개발자 모드에서 별도 Identity 두 개(`…MarkdownEditor.IconFix` = 1.4.2 레이아웃, `…MarkdownEditor.NoPri` = 같은 레이아웃에서 PRI 만 뺀 1.4.1 재현)를 나란히 등록해 어두운 작업 표시줄에서 비교 → NoPri 는 빨간 판, IconFix 는 판 없음. 확인 후 둘 다 제거.
  - `screenshots\taskbar_icon_1.4.2\01_taskbar_nopri_vs_fixed142.png`, `02_taskbar_fixed142_only.png`

### 남은 위험·할 일
- 밝은 작업 표시줄(lightunplated), 시작 메뉴·Alt+Tab 표시는 미확인.
- 스토어 서명된 실제 패키지로 설치해 본 것은 아니다(로컬 레이아웃 등록 기준).
- 이 브랜치는 `feat/free-pro-addon` 위 1커밋이다. Partner Center 의 제출 3·플라이트에 올린 1.4.1 패키지를 1.4.2 로 바꿀지는 오너가 정한다(인증 중인 제출은 건드리지 않음).

## Pro 가격 인하 — US$0.99 (2026-12-10)

- 오너 결정으로 `nebulanote_pro` 기본 가격을 $2.99 에서 **US$0.99** 로 내렸다. 애드온 Submission 2 로 2026-12-10에 인증 제출했다.
- 위 "Partner Center 기록 (2026-11-30)"과 "오너 할 일"의 $2.99 는 당시 기록이라 그대로 둔다. 지금 기준은 이 절이다.
- 앱의 가격 표시는 Store에서 받은 값이라 코드 변경이 없다. `store_gateway.py` 의 `$2.99 (dev)` 와 테스트의 `$2.99` 는 개발·시험용 가짜 값이다.
