# Microsoft Store 등록 정보 키트 (v1.3.0 → v1.4.0 무료 + Pro)

> **v1.4.0 변경(2026-11-30)**: 앱은 **무료**, Pro 기능은 애드온 `nebulanote_pro`(Durable, 평생, Store ID `9P19TZGZQQ96`)로 판다.
> **Pro 가격은 US$0.99** 다. 처음에는 $2.99 였고 2026-12-10에 내렸다. 앱 화면의 가격은 Store에서 읽어 오므로 코드는 바꾸지 않았다.
> 7일 체험은 없앴다. 무료/Pro 경계·심사 순서·Partner Center 기록은
> `conductor/tracks/track_20261130_free_pro_addon/` (plan.md, implementation.md) 가 기준이다.
> 실제 Partner Center 목록 문안(4개 언어)은 이 문서 4절이 아니라
> `conductor/tracks/track_20261130_free_pro_addon/listing_1.4.0_free_pro.json` 이 최신이다.
> 아래 1~6절은 1.3.0 당시 기록으로 남겨 둔다.

Partner Center → 제출 → **Store 목록** 화면에 그대로 붙여넣기 위한 문안과 설정 절차를 모은 문서다.
제출 절차는 `docs/MS_STORE_배포가이드.md` 를 따른다.

## 1. 판매 전략 요약

| 항목 | 결정 | 이유 |
|---|---|---|
| 핵심 메시지 | **"오프라인에서 동작하는 Mermaid 19종 + PDF 내보내기"** | 경쟁 앱 대부분이 CDN 로드라서 오프라인에서 다이어그램이 깨진다. 이 차이를 첫 줄에 둔다 |
| UI 언어 | en / ko / ja / zh-CN | 전 세계 판매($2.99)인데 UI가 한국어뿐이던 것이 가장 큰 이탈 요인이었다 |
| 무료 체험 | **7일** 체험 (Partner Center 설정만으로 동작) | 평점이 쌓이기 전의 신규 유료 앱은 체험 없이 결제까지 가기 어렵다 |
| 평점 확보 | 앱 내 `도움말 > ⭐ 스토어에서 평가하기` | 평점 수가 검색 노출과 전환율을 좌우한다 |
| 가격 | $2.99 유지 | 체험판 도입 후 전환율을 보고 조정한다 |

## 2. 무료 체험판 설정 (코드 변경 없음)

1. Partner Center → 앱 → **가격 및 가용성** → **무료 평가판** 드롭다운에서 `7일` 선택
2. 저장 후 새 제출로 게시

동작 방식 ([Microsoft 문서](https://learn.microsoft.com/en-us/windows/uwp/monetize/implement-a-trial-version-of-your-app)):

- 체험 기간에는 모든 기능을 사용할 수 있다.
- **만료 후 앱을 실행하면 앱 대신 Store 구매 대화상자가 뜬다.** 이 차단은 OS가 하므로 앱 코드가 필요 없다.
- 실행 중에 만료되면 그 세션은 계속 쓸 수 있고, 다음 실행부터 차단된다.

> 트레이드오프: 실행 중 만료를 감지해 구매를 유도하려면 `Windows.Services.Store.StoreContext` 연동이 필요하다.
> PyQt 앱에서는 WinRT 바인딩 의존성이 추가로 생기므로 이번 버전에는 넣지 않았다.

## 3. 공통 메타데이터

| 필드 | 값 |
|---|---|
| 제품 이름 | `Nebula Note - Markdown Editor` (예약명, 변경 불가) |
| 카테고리 | 개발자 도구 (보조: 생산성) |
| 지원 언어 | 매니페스트에 en-US, ko-KR, ja-JP, zh-CN 선언 → Store가 자동 표시 |
| 개인정보처리방침 | https://blue-code.github.io/legal/nebula-note/privacy.html |

### 스크린샷 구성 (1920×1080 권장, 언어별로 해당 UI 언어로 촬영)

| 순서 | 장면 | 캡션(영문) |
|---|---|---|
| 1 | 에디터 + 미리보기, 플로우차트·시퀀스 다이어그램이 렌더된 문서 | Write Markdown, see Mermaid diagrams instantly |
| 2 | Mermaid 뷰어 전체 화면, 확대 상태 | Zoom, pan and export diagrams as SVG/PNG |
| 3 | `파일 > 내보내기 > PDF` 결과물을 PDF 뷰어로 연 화면 | One-click PDF export with diagrams and math |
| 4 | 수식(MathJax)이 포함된 기술 문서 | LaTeX math, fully offline |
| 5 | 다크 모드 + 파일 탐색기 + 개요 패널 | Dark mode, file explorer and outline |
| 6 | 포커스 모드 | Distraction-free focus mode |

첫 장이 검색 결과 썸네일이 되므로, 다이어그램이 화면을 크게 차지하는 장면을 1번에 둔다.

#### 영어 스크린샷 6장 (2026-12-02 촬영, `docs/store/screenshots/en-us/`)

게시 중인 en 목록은 2장뿐이라(ASO 점검 2026-12) 영어 UI로 6장을 새로 찍었다. 아직 Partner Center에 올리지 않았다 — 1.4.x 제출이 인증 중이라 다음 제출에서 올린다.

| 파일 | 캡션(en) |
|---|---|
| 01-live-preview.png | Write Markdown, see Mermaid diagrams instantly |
| 02-diagram-viewer.png | Zoom, pan and export diagrams as SVG/PNG |
| 03-math.png | LaTeX math and tables, fully offline |
| 04-dark-outline.png | Dark mode with a live document outline |
| 05-diagram-gallery.png | 19 diagram types: Gantt, pie, mind map and more |
| 06-focus-mode.png | Distraction-free focus mode (Pro) |

- PDF 내보내기 장면(원래 3번)은 PDF 뷰어 창이 필요해 자동 촬영에서 뺐고, 다이어그램 갤러리로 바꿨다.
- 다시 찍기: `capture_en.py`. 사용자 설정(`~/.markdownpro_*`)을 건드리지 않게 `USERPROFILE`/`HOME`을 빈 폴더로 돌려 실행한다. 화면 캡처(grabWindow)는 위에 뜬 다른 창까지 찍혀서 쓰지 않고 위젯 `grab()`으로 찍는다(1600×900, 포커스 모드만 전체 화면 1920×1080).
  ```
  $env:USERPROFILE='<빈 폴더>'; $env:HOME=$env:USERPROFILE
  venv\Scripts\python.exe docs\store\screenshots\capture_en.py . docs\store\screenshots\en-us
  ```

## 4. 언어별 문안

### English (en-US) — 기본 언어

**Description**

```
Nebula Note is a fast, distraction-free Markdown editor built for people who document with diagrams.

Write Markdown on the left and see a live preview on the right — including 19 types of Mermaid diagrams and LaTeX math. Everything is bundled inside the app, so diagrams and equations render even when you are offline.

KEY FEATURES
• Live preview with synchronized scrolling
• 19 Mermaid diagram types: flowchart, sequence, class, state, ER, Gantt, mind map, timeline, Git graph, C4 and more
• Full-screen diagram viewer with vector zoom, pan, and SVG / PNG / high-resolution PNG export
• One-click PDF export that keeps your diagrams and math
• LaTeX math rendering (MathJax, works offline)
• File explorer, document outline and statistics
• Snippets, auto-completion, find & replace with regex
• Focus mode, dark mode and custom CSS
• Drag-and-drop images, automatic draft recovery, reopen last file on startup
• Available in English, Korean, Japanese and Simplified Chinese

Try it free for 7 days. Your documents stay on your PC — no account, no cloud, no tracking.
```

**What's new in this version**

```
• New: Interface available in English, Japanese and Simplified Chinese
• New: One-click PDF export (Ctrl+Shift+E) — dark mode documents print on a white page
• New: Example templates and diagrams in English
• Export dialogs now default to the document's folder and name
```

**Product features** (최대 20개, 각 200자)

```
19 Mermaid diagram types with live preview
Works fully offline — diagrams and math are bundled
One-click PDF export with diagrams and math
Full-screen diagram viewer with SVG/PNG export
LaTeX math rendering
Focus mode and dark mode
File explorer, outline and document statistics
English, Korean, Japanese and Chinese interface
```

**Search terms** (최대 7개)

```
markdown editor, mermaid, diagram, markdown pdf, flowchart, offline editor, md viewer
```

### 한국어 (ko-KR)

**설명**

```
Nebula Note 는 다이어그램과 함께 문서를 쓰는 사람을 위한 빠르고 깔끔한 마크다운 에디터입니다.

왼쪽에 마크다운을 쓰면 오른쪽에 바로 미리보기가 나타납니다. Mermaid 다이어그램 19종과 LaTeX 수식까지 실시간으로 렌더링됩니다. 모든 라이브러리가 앱에 내장되어 있어 인터넷이 없어도 다이어그램과 수식이 그대로 표시됩니다.

주요 기능
• 동기 스크롤 실시간 미리보기
• Mermaid 19종: 플로우차트, 시퀀스, 클래스, 상태, ER, 간트, 마인드맵, 타임라인, Git 그래프, C4 등
• 전체 화면 다이어그램 뷰어 — 벡터 확대·이동, SVG / PNG / 고해상도 PNG 내보내기
• 다이어그램과 수식을 그대로 담는 원클릭 PDF 내보내기
• LaTeX 수식 (MathJax, 오프라인 동작)
• 파일 탐색기, 문서 개요, 문서 통계
• 스니펫, 자동 완성, 정규식 찾기/바꾸기
• 포커스 모드, 다크 모드, 커스텀 CSS
• 이미지 드래그 앤 드롭, 드래프트 자동 복구, 마지막 파일 자동 열기
• 한국어 · 영어 · 일본어 · 중국어(간체) 지원

7일 무료 체험 후 구매하세요. 문서는 내 PC 에만 저장됩니다 — 계정, 클라우드, 추적 없음.
```

**이 버전의 새로운 기능**

```
• 신규: 영어 · 일본어 · 중국어(간체) 화면 지원
• 신규: 원클릭 PDF 내보내기 (Ctrl+Shift+E) — 다크 모드에서도 흰 바탕으로 출력
• 내보내기 대화상자가 문서와 같은 폴더·이름으로 열립니다
• 도움말 메뉴에 스토어 평가 바로가기 추가
```

**검색어**

```
마크다운, 마크다운 에디터, mermaid, 다이어그램, 플로우차트, markdown pdf, md 뷰어
```

### 日本語 (ja-JP)

**説明**

```
Nebula Note は、図を使ってドキュメントを書く人のための、軽快でシンプルな Markdown エディターです。

左側に Markdown を書くと、右側にリアルタイムでプレビューが表示されます。19 種類の Mermaid ダイアグラムと LaTeX 数式にも対応。ライブラリはすべてアプリに同梱されているため、オフラインでも図や数式が正しく表示されます。

主な機能
• スクロール同期付きリアルタイムプレビュー
• Mermaid 19 種類：フローチャート、シーケンス図、クラス図、状態遷移図、ER 図、ガントチャート、マインドマップ、タイムライン、Git グラフ、C4 など
• 全画面ダイアグラムビューアー（ベクター拡大・移動、SVG / PNG / 高解像度 PNG 出力）
• 図と数式をそのまま残すワンクリック PDF エクスポート
• LaTeX 数式（MathJax、オフライン対応）
• ファイルエクスプローラー、アウトライン、ドキュメント統計
• スニペット、自動補完、正規表現による検索/置換
• 集中モード、ダークモード、カスタム CSS
• 画像のドラッグ＆ドロップ、下書きの自動復元、前回のファイルを自動で開く
• 日本語・英語・韓国語・中国語（簡体字）に対応

7 日間無料でお試しいただけます。ドキュメントは PC 内にのみ保存されます。アカウント不要、クラウドなし、トラッキングなし。
```

**このバージョンの新機能**

```
• 新機能：日本語・英語・中国語（簡体字）の画面表示に対応
• 新機能：ワンクリック PDF エクスポート（Ctrl+Shift+E）— ダークモードでも白背景で出力
• サンプルテンプレートとダイアグラムを英語でも提供
```

**検索キーワード**

```
markdown エディター, mermaid, ダイアグラム, フローチャート, markdown pdf, オフライン, md ビューアー
```

### 简体中文 (zh-CN)

**说明**

```
Nebula Note 是一款为“用图表写文档”的人打造的轻快、专注的 Markdown 编辑器。

在左侧输入 Markdown，右侧即时显示预览，支持 19 种 Mermaid 图表和 LaTeX 数学公式。所有库均内置于应用中，即使离线也能正常渲染图表和公式。

主要功能
• 同步滚动的实时预览
• 19 种 Mermaid 图表：流程图、时序图、类图、状态图、ER 图、甘特图、思维导图、时间线、Git 图、C4 等
• 全屏图表查看器：矢量缩放、平移，导出 SVG / PNG / 高分辨率 PNG
• 一键导出 PDF，完整保留图表和公式
• LaTeX 数学公式（MathJax，离线可用）
• 文件资源管理器、文档大纲、文档统计
• 代码片段、自动补全、支持正则的查找/替换
• 专注模式、深色模式、自定义 CSS
• 拖放插入图片、草稿自动恢复、启动时打开上次的文件
• 支持简体中文、英语、日语、韩语界面

可免费试用 7 天。文档仅保存在你的电脑上——无需账号，无云端，无跟踪。
```

**此版本的新增功能**

```
• 新增：简体中文、英语、日语界面
• 新增：一键导出 PDF（Ctrl+Shift+E）——深色模式下也以白色背景输出
• 示例模板和图表提供英文版本
```

**搜索词**

```
markdown 编辑器, mermaid, 流程图, 图表, markdown pdf, 离线编辑器, md 查看器
```

## 5. 제출 체크리스트 (v1.3.0)

- [ ] `app_version.py` = `1.3.0` 확인 (스토어는 이전보다 높은 버전만 허용)
- [ ] `build_msix.ps1` 로 `dist\NebulaNote-1.3.0-x64.msix` 빌드
- [ ] Store 목록에 **영어 / 일본어 / 중국어(간체) 언어 추가** 후 위 문안 입력
- [ ] 영어 설명에서 기존 **"UI 현재 한국어" 문구 삭제**
- [ ] 언어별 스크린샷 교체 (최소 1번·3번 장면)
- [ ] 가격 및 가용성 → 무료 평가판 `7일`
- [ ] 제출 후 Store 페이지에서 지원 언어 4개가 표시되는지 확인

## 6. 알려진 제약

- 다크 모드에서 PDF로 내보내면 본문은 흰 바탕으로 출력되지만, **Mermaid 다이어그램은 다크 테마 색을 유지**한다. SVG가 렌더링 시점의 테마 색으로 고정되기 때문이다. 밝은 다이어그램이 필요하면 라이트 모드에서 내보낸다.
- 예제·템플릿 본문은 ko/en 두 가지만 있다. 일본어·중국어 UI에서는 영어 예제가 표시된다.
- 언어 변경은 앱을 다시 시작해야 적용된다.
