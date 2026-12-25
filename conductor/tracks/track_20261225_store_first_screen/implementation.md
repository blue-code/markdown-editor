[Document Path]
\conductor\tracks\track_20261225_store_first_screen\implementation.md

---
트랙ID: track_20261225_store_first_screen
문서경로: \conductor\tracks\track_20261225_store_first_screen\implementation.md
프로젝트명: markdown-editor (Nebula Note)
작업일시: 2026-12-25
작성자: Kent
문서유형: Implementation
세션목적: Microsoft Store 목록 첫 화면(제목·짧은 설명·첫 문단·스크린숏·검색어) 개선과 제출
track_status: draft
depends_on:
  - track_20261130_free_pro_addon
impact_matrix:
  track_20261130_free_pro_addon: Low
---

# Store 첫 화면 개선 (Store ID 9MV861N790ZF)

## 1. 구현 전략

- 결과: Submission 6을 **2026-12-25 09:29(KST)** 에 인증 제출했다. 제출 직후 상태는 "Update in certification"이다. 통과하면 자동 게시된다.
- 배경: 무료로 바꾼 뒤 2주 동안 조회 100회에 받기 시도 2회였다.
- 바꾼 칸: 제목, 짧은 설명, 설명 첫 문단, 스크린숏과 캡션, 검색어. 4개 언어(ko-kr, en-us, ja-jp, zh-cn) 모두 바꿨다.
- 그대로 둔 것: 가격, 속성, 연령 등급, 패키지(1.4.2), 제출 옵션, 설명 둘째 문단부터 끝, 새 기능 안내, 기능 목록, 로고.

### 조사에서 본 것 (2026-12-25)

- 검색어 69개(미국·한국·일본·중국)의 Store 웹 검색 상위 20개에 이 앱은 한 번도 없었다. 받기율만큼 노출도 문제다.
- 현지 말로 찾은 결과의 위쪽에는 제목에 그 말이 든 앱이 많다(`Markdown 에디터 - MarkMono`, `Mado - Markdown エディタ`, `Markdown 编辑器`). 우리 제목은 네 언어 모두 영어였다.
- 경쟁 앱 첫 스크린숏: Typedown은 큰 한 줄 문구와 앱 창, MarkMono는 "무료 Markdown 에디터 & 뷰어" 문구와 기기 그림, The Readme와 Mado는 편집기와 미리보기를 나란히 보여 준다.
- 우리 첫 장은 문구 없는 앱 화면이라 작게 보면 무엇을 하는 앱인지 알기 어려웠다. 일본어와 중국어는 스크린숏이 2장뿐이었다.

## 2. 언어별 전후 비교

전체 글은 `listing_before_after.json`에 있다.

### 한국어 (`ko-kr`)

| 칸 | 전 | 후 |
|---|---|---|
| 제목 | Nebula Note - Markdown Editor | Nebula Note - 마크다운 에디터 & 뷰어 |
| 짧은 설명 | 마크다운을 쓰면서 Mermaid 다이어그램과 LaTeX 수식을 실시간으로 확인하는 무료 데스크톱 에디터. 인터넷 없이도 동작하고, 광고와 데이터 수집이 없습니다. 한 번 구매하는 Pro 로 원클릭 PDF 내보내기를 더할 수 있습니다. | Windows용 무료 마크다운 에디터 겸 뷰어. .md 파일을 열거나 쓰면 표, 코드, LaTeX 수식, Mermaid 다이어그램이 글 옆에 바로 보입니다. 계정과 광고가 없고 인터넷 없이도 동작합니다. PDF 내보내기는 한 번만 구매하는 Pro 에서 쓸 수 있습니다. |
| 설명 첫 문단 | Nebula Note는 마크다운 문서를 쓰면서 Mermaid 다이어그램과 수식을 바로 옆에서 실시간으로 확인할 수 있는 무료 데스크톱 마크다운 에디터입니다. | Nebula Note는 개발자, 학생, .md 파일로 글을 정리하는 모든 분을 위한 무료 마크다운 에디터 겸 뷰어입니다. 왼쪽에 쓰면 오른쪽에 완성된 문서가 보입니다. 표, 코드, 수식, Mermaid 다이어그램이 입력하는 즉시 나타납니다. 계정도, 광고도, 기간 제한도 없습니다. |
| 캡션(순서대로) | 1. LaTeX 수식과 시퀀스 다이어그램을 한 화면에서<br>2. 표와 플로차트까지, 인터넷 없이 실시간 미리보기<br>3. 마크다운을 쓰면 Mermaid 다이어그램이 바로 보입니다<br>4. 문서 개요와 함께 쓰는 다크 모드 | 1. 마크다운을 쓰면 다이어그램이 바로 보입니다<br>2. .md 파일을 열어 보기 좋게 읽으세요<br>3. 수식도 글 옆에서 바로 확인하세요<br>4. 개요를 보며 쓰는 다크 모드 |
| 검색어 | 마크다운, 마크다운 에디터, mermaid, 다이어그램, 플로우차트, markdown pdf, md 뷰어 | 마크다운 에디터, 마크다운 뷰어, 마크다운 편집기, md 파일 열기, 머메이드 다이어그램, 순서도, markdown |

### 영어(기본) (`en-us`)

| 칸 | 전 | 후 |
|---|---|---|
| 제목 | Nebula Note - Markdown Editor | Nebula Note - Markdown Editor & Viewer |
| 짧은 설명 | A free desktop Markdown editor with live Mermaid diagrams and LaTeX math. Works fully offline, with no ads and no data collection. A one-time Pro upgrade adds one-click PDF export. | Free Markdown editor and viewer for Windows. Open or write .md files and see tables, code, LaTeX math and Mermaid diagrams rendered beside your text. No account, no ads, works offline. An optional one-time Pro upgrade adds PDF export. |
| 설명 첫 문단 | Nebula Note is a free desktop Markdown editor that renders Mermaid diagrams and math right next to your text, in real time. | Nebula Note is a free Markdown editor and viewer for developers, students and anyone who keeps notes in .md files. Write on the left and see the finished page on the right: tables, code, math and Mermaid diagrams appear as you type. There is no account, no ads and no time limit. |
| 캡션(순서대로) | 1. Write Markdown, see Mermaid diagrams instantly<br>2. Zoom, pan and export diagrams as SVG/PNG<br>3. LaTeX math and tables, fully offline<br>4. Dark mode with a live document outline<br>5. 19 diagram types: Gantt, pie, mind map and more<br>6. Distraction-free focus mode (Pro) | 1. Write Markdown. See diagrams instantly.<br>2. Open any .md file and read it properly<br>3. LaTeX math, right next to your notes<br>4. Dark mode with a live outline<br>5. 19 diagram types: Gantt, pie, mind map and more<br>6. Distraction-free focus mode (Pro) |
| 검색어 | markdown editor, mermaid, markdown viewer, markdown pdf, flowchart, offline editor, md viewer | markdown viewer, md file reader, mermaid diagram, readme editor, markdown to pdf, flowchart, latex math |

### 일본어 (`ja-jp`)

| 칸 | 전 | 후 |
|---|---|---|
| 제목 | Nebula Note - Markdown Editor | Nebula Note - Markdown エディタ & ビューア |
| 짧은 설명 | Mermaid ダイアグラムと LaTeX 数式をリアルタイムで確認できる無料のデスクトップ Markdown エディター。完全オフライン動作、広告・データ収集なし。買い切りの Pro でワンクリック PDF 書き出しを追加できます。 | Windows 用の無料 Markdown エディタ兼ビューア。.md ファイルを開いたり書いたりすると、表、コード、LaTeX 数式、Mermaid の図が文章の隣に表示されます。アカウント不要、広告なし、オフライン対応。PDF 書き出しは買い切りの Pro で使えます。 |
| 설명 첫 문단 | Nebula Note は、テキストのすぐ隣で Mermaid ダイアグラムと数式をリアルタイムに表示する無料のデスクトップ Markdown エディターです。 | Nebula Note は、開発者や学生、.md ファイルでメモを残すすべての方のための、無料の Markdown エディタ兼ビューアです。左に書くと、右に仕上がりが表示されます。表、コード、数式、Mermaid の図が入力と同時に現れます。アカウントも広告も期間の制限もありません。 |
| 캡션(순서대로) | 1. Markdown を書くと Mermaid の図がすぐに表示<br>2. アウトライン付きのダークモード | 1. Markdown を書くと、図がすぐ見える<br>2. .md ファイルを開いて、きれいに読む<br>3. 数式も文章のすぐ隣で確認<br>4. アウトラインを見ながら書くダークモード |
| 검색어 | markdown エディター, mermaid, ダイアグラム, フローチャート, markdown pdf, オフライン, md ビューアー | マークダウン エディタ, markdown エディター, markdown ビューア, md ファイル 開く, mermaid 図, フローチャート, シーケンス図 |

### 중국어 간체 (`zh-cn`)

| 칸 | 전 | 후 |
|---|---|---|
| 제목 | Nebula Note - Markdown Editor | Nebula Note - Markdown 编辑器 & 阅读器 |
| 짧은 설명 | 实时预览 Mermaid 图表和 LaTeX 公式的免费桌面 Markdown 编辑器。完全离线可用，无广告，不收集数据。一次性购买 Pro 即可一键导出 PDF。 | 适用于 Windows 的免费 Markdown 编辑器和阅读器。打开或编写 .md 文件，表格、代码、LaTeX 公式和 Mermaid 图表即时显示在文字旁边。无需账号，无广告，离线可用。一次性购买 Pro 即可导出 PDF。 |
| 설명 첫 문단 | Nebula Note 是一款免费的桌面 Markdown 编辑器，可以在文字旁边实时渲染 Mermaid 图表和数学公式。 | Nebula Note 是一款免费的 Markdown 编辑器和阅读器，适合开发者、学生，以及所有用 .md 文件记笔记的人。左侧书写，右侧即时呈现成品：表格、代码、公式和 Mermaid 图表随输入显示。无需账号，没有广告，也没有时间限制。 |
| 캡션(순서대로) | 1. 编写 Markdown，即时查看 Mermaid 图表<br>2. 带文档大纲的深色模式 | 1. 编写 Markdown，图表即时呈现<br>2. 打开 .md 文件，清晰阅读<br>3. 数学公式，就在文字旁边<br>4. 带实时大纲的深色模式 |
| 검색어 | markdown 编辑器, mermaid, 流程图, 图表, markdown pdf, 离线编辑器, md 查看器 | markdown 编辑器, markdown 阅读器, md 文件阅读器, md 编辑器, mermaid 图表, 流程图, 时序图 |

## 3. 스크린숏

- 경로: `screenshots/<언어>/01.png`~`04.png` (1920×1080). 첫 장은 `screenshots/<언어>/01.png`다.
- 순서: 01 다이어그램이 든 설계 문서, 02 회의록(.md 읽기), 03 수식, 04 다크 모드와 개요.
- 영어의 5번(다이어그램 모음)과 6번(포커스 모드)은 전에 올린 그림을 그대로 뒀다.
- 게시본과 같은 1.4.2 코드(로컬 브랜치 `fix/taskbar-icon`)를 실행해 찍고, 위에 문구를 얹었다. 창 아래쪽은 그림 밖으로 조금 잘린다.
- 일본어·중국어는 그 나라 Windows 기본 글꼴이 나오도록 촬영 때만 글꼴을 지정했다. 파일 아이콘도 이 PC의 연결 프로그램 로고 대신 기본 아이콘을 썼다.
- 다시 찍기: `python tools/capture.py <앱 폴더> <출력 폴더> <en|ko|ja|zh>`. 사용자 설정은 임시 폴더로 돌려 건드리지 않는다.

## 4. 제목

Partner Center에서 이름 4개를 추가 예약하고 목록에만 썼다. 기존 이름 `Nebula Note - Markdown Editor`도 예약된 채로 남아 있다. 패키지는 그대로라 설치한 뒤 보이는 앱 이름은 바뀌지 않는다.

## 5. 저장 확인

- 가져온 뒤 설명·새 기능·짧은 설명·기능 10개·검색어 7개를 언어별로 해시 비교해 원본과 같음을 확인했다.
- CSV를 가져온 뒤 네 언어 모두 스크린숏 두 장의 순서가 바뀌어 되돌렸고, 목록 API로 순서와 캡션을 확인했다.
- 제출 직전 개요에서 가격·속성·패키지·제출 옵션은 "Unchanged", 연령 등급은 "Complete"였다.

## 6. 남은 일

- 인증 결과 확인. 게시된 뒤 2~4주의 조회·받기 시도를 앞의 값(조회 100, 받기 시도 2)과 비교한다.
- 게시된 뒤 같은 검색어로 순위를 다시 본다.
