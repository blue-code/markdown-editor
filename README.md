# Nebula Note

> 오프라인에서 동작하는 Mermaid 19종 · LaTeX 수식 · 원클릭 PDF 내보내기를 갖춘 마크다운 에디터

[![Microsoft Store](https://img.shields.io/badge/Microsoft%20Store-9MV861N790ZF-0078D4.svg)](https://apps.microsoft.com/detail/9MV861N790ZF)
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)]()
[![PyQt6](https://img.shields.io/badge/PyQt6-6.4+-green.svg)]()
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)]()

현재 버전은 `app_version.py` 의 `APP_VERSION` 이 단일 출처다. 정보 창, MSIX, 빌드 산출물 파일명이 모두 이 값을 읽는다.

## ✨ 주요 기능

### 📝 마크다운 편집
- **실시간 미리보기** + 동기 스크롤
- **구문 강조**, **자동 완성**, **스니펫**(Tab 확장)
- **찾기/바꾸기** — 대소문자·전체 단어·정규식
- **이미지 드래그 앤 드롭** — 문서 옆 `assets/` 로 복사 후 링크 자동 삽입
- **드래프트 자동 복구**, **마지막 파일 자동 열기**, 외부 변경 감지

### 📊 Mermaid 다이어그램 (19종, 오프라인)

| 카테고리 | 다이어그램 |
|----------|-----------|
| **플로우** | Flowchart (TD/LR), Block Diagram |
| **시퀀스** | Sequence |
| **구조** | Class, ER, C4 Context |
| **상태** | State Diagram |
| **프로젝트** | Gantt, Timeline, User Journey, Kanban |
| **데이터** | Pie Chart, XY Chart, Sankey, Quadrant |
| **기타** | Mindmap, Git Graph, Requirement |

Mermaid 와 MathJax 는 `assets/` 에 번들되어 있어 **인터넷 연결 없이도 렌더링된다**.

### 🔍 Mermaid 뷰어
- 벡터 재렌더 확대/축소, 커서 기준 줌, 드래그 패닝
- 여러 다이어그램 사이 이동 (← / →)
- 전체 화면, SVG · PNG · PNG @2x 내보내기

### 📤 내보내기
- **PDF** — `Ctrl+Shift+E`, 미리보기 결과(다이어그램·수식 포함)를 그대로 저장. 다크 모드에서도 본문은 흰 바탕으로 출력
- **HTML** — 받는 사람 PC 에서도 열리도록 라이브러리 경로를 CDN 으로 치환
- **인쇄 미리보기** — `Ctrl+P`

### 🌐 다국어 UI
- 한국어 · English · 日本語 · 简体中文
- 최초 실행 시 시스템 언어를 따르고(미지원 언어는 영어), `보기 > 🌐 언어` 에서 변경 — 재시작 후 적용
- 예제·템플릿 본문은 한국어/영어 두 벌 (일본어·중국어 UI 는 영어 예제 표시)

### 🛠️ 그 밖에
- 포커스 모드, 다크 모드, 커스텀 CSS
- 파일 탐색기, 문서 개요(TOC), 문서 통계, 단어 목표
- 예제 템플릿(README, 회의록, 기술 문서, 블로그), 이모지 선택기
- 표 정렬, 줄 정렬, 빈 줄 제거

## 📦 설치

### Microsoft Store (권장)

[Microsoft Store 에서 설치](https://apps.microsoft.com/detail/9MV861N790ZF) — 7일 무료 체험, 자동 업데이트.

### 소스에서 실행

```bash
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python markdown_editor.py
```

## 🔨 빌드

| 대상 | 명령 | 산출물 |
|---|---|---|
| Windows EXE | `build_exe.bat` | `dist\Nebula Note\Nebula Note.exe` |
| NSIS 설치 파일 | `build_installer.bat` (NSIS 가 PATH 에 필요) | `dist\NebulaNote-Setup.exe` |
| Microsoft Store MSIX | `powershell -ExecutionPolicy Bypass -File build_msix.ps1` | `dist\NebulaNote-<버전>-x64.msix` |
| macOS DMG | `./build_dmg.sh` | `dist/Nebula Note-<버전>.dmg` |

- EXE 빌드 직후 `prune_build.ps1` 이 불필요한 Chromium 리소스를 제거한다. 지원 언어(ko/ja/zh-CN)의 Qt 번역은 유지된다.
- 스토어 제출 절차: [`docs/MS_STORE_배포가이드.md`](docs/MS_STORE_배포가이드.md)
- 스토어 등록 문안·체험판 설정: [`docs/STORE_LISTING.md`](docs/STORE_LISTING.md)

## ⌨️ 단축키

| 단축키 | 기능 |
|--------|------|
| `Ctrl+N` / `Ctrl+O` / `Ctrl+S` | 새 문서 / 열기 / 저장 |
| `Ctrl+Shift+S` | 다른 이름으로 저장 |
| `F5` | 디스크에서 다시 읽기 |
| `Ctrl+Shift+E` | PDF 내보내기 |
| `Ctrl+P` | 인쇄 미리보기 |
| `Ctrl+F` | 찾기/바꾸기 |
| `Ctrl+1/2/3/4` | 제목 1/2/3/4 |
| `Ctrl+B` / `Ctrl+I` | 굵게 / 기울임 |
| `Ctrl+K` | 링크 삽입 |
| `Ctrl+D` | 날짜 삽입 |
| `Ctrl+M` | Mermaid 뷰어 |
| `F11` / `Esc` | 포커스 모드 / 종료 |
| `Tab` | 스니펫 확장 |

### Mermaid 뷰어

| 단축키 | 기능 |
|--------|------|
| `← / →` | 이전 / 다음 다이어그램 |
| `F` | 화면에 맞춤 |
| `0` | 실제 크기 (1:1) |
| `Ctrl + / -`, `Ctrl+휠` | 확대 / 축소 |
| `휠` / `Shift+휠` / 드래그 | 패닝 |
| 더블클릭 | fit ↔ 1:1 |
| `F11` | 전체 화면 |

## 📁 프로젝트 구조

```
markdown-editor/
├── markdown_editor.py     # 메인 창·에디터·미리보기·다이얼로그
├── i18n.py                # 언어 결정, tr() 번역 함수
├── translations.py        # UI 번역 카탈로그 (ko 원문 → en/zh/ja)
├── sample_content_en.py   # 영어판 Mermaid 예제·문서 템플릿
├── store_links.py         # 스토어 평가 URL, 내보내기 기본 파일명
├── mermaid_utils.py       # Mermaid 블록 추출
├── store_packaging.py     # MSIX 스테이징·매니페스트 생성
├── app_version.py         # 버전 단일 출처
├── assets/                # 번들 Mermaid · MathJax
├── msix/                  # AppxManifest 템플릿
├── tests/                 # unittest
└── docs/                  # 배포 가이드, 스토어 등록 키트
```

## 🌐 번역 추가·수정

1. UI 코드에서 문구를 `tr("한국어 원문")` 으로 감싼다. 변수는 `tr("저장됨: {path}", path=p)` 처럼 넘긴다.
2. `translations.py` 의 `_ROWS` 에 `(원문, English, 简体中文, 日本語)` 행을 추가한다.
3. `python -m unittest discover -s tests -v` — 누락된 번역, 자리표시자 불일치, 번역문에 남은 한글을 테스트가 잡아준다.

## 🔧 설정 파일

| 파일 | 위치 | 내용 |
|------|------|------|
| 설정 | `~/.markdownpro_config.json` | 다크 모드, UI 언어, 최근 파일, 단어 목표 |
| 스니펫 | `~/.markdownpro_snippets.json` | 커스텀 스니펫 |
| 드래프트 | `~/.markdownpro_draft.json` | 미저장 작업 자동 복구용 |
| 백업 | `~/.markdownpro_backups/` | 수동 백업 파일 |

## ⚠️ 문제 해결

### Mermaid 나 수식이 렌더링되지 않음
- `assets/mermaid/mermaid.min.js`, `assets/mathjax/tex-svg-full.js` 가 있는지 확인한다 (빌드 시 번들 누락 여부).
- `pip install PyQt6-WebEngine` 설치 여부를 확인한다.

### 다크 모드 PDF 의 다이어그램이 어둡게 나옴
Mermaid SVG 는 렌더링 시점의 테마 색으로 고정된다. 밝은 다이어그램이 필요하면 라이트 모드에서 내보낸다.

### macOS 보안 경고
```bash
xattr -cr "/Applications/Nebula Note.app"
```

## 📄 라이선스

MIT License
