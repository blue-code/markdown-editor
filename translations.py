"""UI 번역 카탈로그.

한 행 = (한국어 원문, English, 简体中文, 日本語).
행 단위로 두면 언어 간 키가 어긋날 일이 없고, 문구를 고칠 때 네 언어를 한눈에 비교할 수 있다.
{name} 자리표시자는 원문과 동일하게 유지해야 한다 (tests/test_i18n.py 가 검사).
새 문구 추가: markdown_editor.py 에서 tr("원문") 으로 감싸고 여기 행을 추가 → 테스트가 누락을 잡아준다.
"""

_SHORTCUTS_KO = """
<h3>에디터</h3>
<table>
<tr><td><b>Ctrl+N</b></td><td>새 문서</td></tr>
<tr><td><b>Ctrl+O</b></td><td>열기</td></tr>
<tr><td><b>Ctrl+S</b></td><td>저장</td></tr>
<tr><td><b>Ctrl+F</b></td><td>찾기/바꾸기</td></tr>
<tr><td><b>Ctrl+1/2/3/4</b></td><td>제목 1/2/3/4</td></tr>
<tr><td><b>Ctrl+B</b></td><td>굵게</td></tr>
<tr><td><b>Ctrl+I</b></td><td>기울임</td></tr>
<tr><td><b>Ctrl+K</b></td><td>링크</td></tr>
<tr><td><b>Ctrl+M</b></td><td>Mermaid 뷰어</td></tr>
<tr><td><b>Ctrl+D</b></td><td>날짜 삽입</td></tr>
<tr><td><b>F11</b></td><td>포커스 모드</td></tr>
<tr><td><b>Tab</b></td><td>스니펫 확장</td></tr>
<tr><td><b>Esc</b></td><td>포커스 모드 종료</td></tr>
</table>
<h3>Mermaid 뷰어</h3>
<table>
<tr><td><b>← / →</b></td><td>이전 / 다음 다이어그램</td></tr>
<tr><td><b>F</b></td><td>화면에 맞춤</td></tr>
<tr><td><b>0</b></td><td>실제 크기 (1:1)</td></tr>
<tr><td><b>Ctrl + / -</b></td><td>확대 / 축소</td></tr>
<tr><td><b>Ctrl+휠</b></td><td>커서 기준 확대/축소</td></tr>
<tr><td><b>휠 / Shift+휠</b></td><td>세로 / 가로 패닝</td></tr>
<tr><td><b>드래그</b></td><td>자유 이동</td></tr>
<tr><td><b>더블클릭</b></td><td>fit ↔ 1:1 토글</td></tr>
<tr><td><b>F11</b></td><td>전체 화면</td></tr>
<tr><td><b>Esc</b></td><td>닫기</td></tr>
</table>
"""

_SHORTCUTS_EN = """
<h3>Editor</h3>
<table>
<tr><td><b>Ctrl+N</b></td><td>New document</td></tr>
<tr><td><b>Ctrl+O</b></td><td>Open</td></tr>
<tr><td><b>Ctrl+S</b></td><td>Save</td></tr>
<tr><td><b>Ctrl+F</b></td><td>Find/Replace</td></tr>
<tr><td><b>Ctrl+1/2/3/4</b></td><td>Heading 1/2/3/4</td></tr>
<tr><td><b>Ctrl+B</b></td><td>Bold</td></tr>
<tr><td><b>Ctrl+I</b></td><td>Italic</td></tr>
<tr><td><b>Ctrl+K</b></td><td>Link</td></tr>
<tr><td><b>Ctrl+M</b></td><td>Mermaid viewer</td></tr>
<tr><td><b>Ctrl+D</b></td><td>Insert date</td></tr>
<tr><td><b>F11</b></td><td>Focus mode</td></tr>
<tr><td><b>Tab</b></td><td>Expand snippet</td></tr>
<tr><td><b>Esc</b></td><td>Exit focus mode</td></tr>
</table>
<h3>Mermaid viewer</h3>
<table>
<tr><td><b>← / →</b></td><td>Previous / next diagram</td></tr>
<tr><td><b>F</b></td><td>Fit to window</td></tr>
<tr><td><b>0</b></td><td>Actual size (1:1)</td></tr>
<tr><td><b>Ctrl + / -</b></td><td>Zoom in / out</td></tr>
<tr><td><b>Ctrl+Wheel</b></td><td>Zoom around cursor</td></tr>
<tr><td><b>Wheel / Shift+Wheel</b></td><td>Pan vertically / horizontally</td></tr>
<tr><td><b>Drag</b></td><td>Pan freely</td></tr>
<tr><td><b>Double-click</b></td><td>Toggle fit ↔ 1:1</td></tr>
<tr><td><b>F11</b></td><td>Full screen</td></tr>
<tr><td><b>Esc</b></td><td>Close</td></tr>
</table>
"""

_SHORTCUTS_ZH = """
<h3>编辑器</h3>
<table>
<tr><td><b>Ctrl+N</b></td><td>新建文档</td></tr>
<tr><td><b>Ctrl+O</b></td><td>打开</td></tr>
<tr><td><b>Ctrl+S</b></td><td>保存</td></tr>
<tr><td><b>Ctrl+F</b></td><td>查找/替换</td></tr>
<tr><td><b>Ctrl+1/2/3/4</b></td><td>标题 1/2/3/4</td></tr>
<tr><td><b>Ctrl+B</b></td><td>粗体</td></tr>
<tr><td><b>Ctrl+I</b></td><td>斜体</td></tr>
<tr><td><b>Ctrl+K</b></td><td>链接</td></tr>
<tr><td><b>Ctrl+M</b></td><td>Mermaid 查看器</td></tr>
<tr><td><b>Ctrl+D</b></td><td>插入日期</td></tr>
<tr><td><b>F11</b></td><td>专注模式</td></tr>
<tr><td><b>Tab</b></td><td>展开代码片段</td></tr>
<tr><td><b>Esc</b></td><td>退出专注模式</td></tr>
</table>
<h3>Mermaid 查看器</h3>
<table>
<tr><td><b>← / →</b></td><td>上一个 / 下一个图表</td></tr>
<tr><td><b>F</b></td><td>适应窗口</td></tr>
<tr><td><b>0</b></td><td>实际大小 (1:1)</td></tr>
<tr><td><b>Ctrl + / -</b></td><td>放大 / 缩小</td></tr>
<tr><td><b>Ctrl+滚轮</b></td><td>以光标为中心缩放</td></tr>
<tr><td><b>滚轮 / Shift+滚轮</b></td><td>纵向 / 横向平移</td></tr>
<tr><td><b>拖动</b></td><td>自由移动</td></tr>
<tr><td><b>双击</b></td><td>适应 ↔ 1:1 切换</td></tr>
<tr><td><b>F11</b></td><td>全屏</td></tr>
<tr><td><b>Esc</b></td><td>关闭</td></tr>
</table>
"""

_SHORTCUTS_JA = """
<h3>エディター</h3>
<table>
<tr><td><b>Ctrl+N</b></td><td>新規ドキュメント</td></tr>
<tr><td><b>Ctrl+O</b></td><td>開く</td></tr>
<tr><td><b>Ctrl+S</b></td><td>保存</td></tr>
<tr><td><b>Ctrl+F</b></td><td>検索/置換</td></tr>
<tr><td><b>Ctrl+1/2/3/4</b></td><td>見出し 1/2/3/4</td></tr>
<tr><td><b>Ctrl+B</b></td><td>太字</td></tr>
<tr><td><b>Ctrl+I</b></td><td>斜体</td></tr>
<tr><td><b>Ctrl+K</b></td><td>リンク</td></tr>
<tr><td><b>Ctrl+M</b></td><td>Mermaid ビューアー</td></tr>
<tr><td><b>Ctrl+D</b></td><td>日付を挿入</td></tr>
<tr><td><b>F11</b></td><td>集中モード</td></tr>
<tr><td><b>Tab</b></td><td>スニペットを展開</td></tr>
<tr><td><b>Esc</b></td><td>集中モードを終了</td></tr>
</table>
<h3>Mermaid ビューアー</h3>
<table>
<tr><td><b>← / →</b></td><td>前 / 次の図</td></tr>
<tr><td><b>F</b></td><td>ウィンドウに合わせる</td></tr>
<tr><td><b>0</b></td><td>実際のサイズ (1:1)</td></tr>
<tr><td><b>Ctrl + / -</b></td><td>拡大 / 縮小</td></tr>
<tr><td><b>Ctrl+ホイール</b></td><td>カーソル位置を基準に拡大縮小</td></tr>
<tr><td><b>ホイール / Shift+ホイール</b></td><td>縦 / 横スクロール</td></tr>
<tr><td><b>ドラッグ</b></td><td>自由に移動</td></tr>
<tr><td><b>ダブルクリック</b></td><td>フィット ↔ 1:1 切り替え</td></tr>
<tr><td><b>F11</b></td><td>全画面</td></tr>
<tr><td><b>Esc</b></td><td>閉じる</td></tr>
</table>
"""

_ROWS = [
    # ---- 메뉴: 파일 ----
    ("파일", "File", "文件", "ファイル"),
    ("새 문서", "New", "新建", "新規"),
    ("열기...", "Open...", "打开...", "開く..."),
    ("열기", "Open", "打开", "開く"),
    ("새로고침", "Reload", "重新加载", "再読み込み"),
    ("최근 파일", "Recent Files", "最近的文件", "最近使ったファイル"),
    ("목록 지우기", "Clear List", "清除列表", "一覧をクリア"),
    ("저장", "Save", "保存", "保存"),
    ("다른 이름으로 저장...", "Save As...", "另存为...", "名前を付けて保存..."),
    ("내보내기", "Export", "导出", "エクスポート"),
    ("인쇄 미리보기...", "Print Preview...", "打印预览...", "印刷プレビュー..."),
    ("백업 생성", "Create Backup", "创建备份", "バックアップを作成"),
    ("종료", "Exit", "退出", "終了"),
    # ---- 메뉴: 편집 ----
    ("편집", "Edit", "编辑", "編集"),
    ("실행 취소", "Undo", "撤销", "元に戻す"),
    ("다시 실행", "Redo", "重做", "やり直し"),
    ("잘라내기", "Cut", "剪切", "切り取り"),
    ("복사", "Copy", "复制", "コピー"),
    ("붙여넣기", "Paste", "粘贴", "貼り付け"),
    ("찾기/바꾸기...", "Find/Replace...", "查找/替换...", "検索/置換..."),
    ("스니펫 관리...", "Manage Snippets...", "管理代码片段...", "スニペットの管理..."),
    # ---- 메뉴: 삽입 ----
    ("삽입", "Insert", "插入", "挿入"),
    ("테이블", "Table", "表格", "表"),
    ("링크", "Link", "链接", "リンク"),
    ("이미지", "Image", "图片", "画像"),
    ("이모지", "Emoji", "表情符号", "絵文字"),
    ("목차 (TOC)", "Table of Contents (TOC)", "目录 (TOC)", "目次 (TOC)"),
    ("현재 날짜", "Current Date", "当前日期", "今日の日付"),
    ("현재 시간", "Current Time", "当前时间", "現在の時刻"),
    ("Mermaid 다이어그램", "Mermaid Diagrams", "Mermaid 图表", "Mermaid ダイアグラム"),
    ("🔍 뷰어 열기", "🔍 Open Viewer", "🔍 打开查看器", "🔍 ビューアーを開く"),
    ("삽입: {name}", "Insert: {name}", "插入: {name}", "挿入: {name}"),
    # ---- 메뉴: 보기 ----
    ("보기", "View", "视图", "表示"),
    ("미리보기", "Preview", "预览", "プレビュー"),
    ("사이드바", "Sidebar", "侧边栏", "サイドバー"),
    ("동기 스크롤", "Sync Scroll", "同步滚动", "スクロール同期"),
    ("🎯 포커스 모드", "🎯 Focus Mode", "🎯 专注模式", "🎯 集中モード"),
    ("다크 모드", "Dark Mode", "深色模式", "ダークモード"),
    ("🌐 언어", "🌐 Language", "🌐 语言", "🌐 言語"),
    ("커스텀 CSS 설정...", "Custom CSS...", "自定义 CSS...", "カスタム CSS..."),
    ("📊 문서 통계", "📊 Document Statistics", "📊 文档统计", "📊 ドキュメント統計"),
    # ---- 메뉴: 도구/도움말 ----
    ("도구", "Tools", "工具", "ツール"),
    ("🎯 단어 목표 설정...", "🎯 Set Word Goal...", "🎯 设置字数目标...", "🎯 単語数の目標..."),
    ("표 정렬", "Format Tables", "格式化表格", "表を整形"),
    ("줄 정렬", "Sort Lines", "排序行", "行を並べ替え"),
    ("빈 줄 제거", "Remove Empty Lines", "删除空行", "空行を削除"),
    ("도움말", "Help", "帮助", "ヘルプ"),
    ("정보", "About", "关于", "バージョン情報"),
    ("단축키", "Keyboard Shortcuts", "快捷键", "キーボードショートカット"),
    ("⭐ 스토어에서 평가하기", "⭐ Rate on Microsoft Store", "⭐ 在 Microsoft Store 中评分", "⭐ Microsoft Store で評価"),
    # ---- 툴바 ----
    ("서식", "Format", "格式", "書式"),
    ("제목 1", "Heading 1", "标题 1", "見出し 1"),
    ("제목 2", "Heading 2", "标题 2", "見出し 2"),
    ("제목 3", "Heading 3", "标题 3", "見出し 3"),
    ("굵게", "Bold", "粗体", "太字"),
    ("기울임", "Italic", "斜体", "斜体"),
    ("취소선", "Strikethrough", "删除线", "取り消し線"),
    ("코드", "Code", "代码", "コード"),
    ("목록", "List", "列表", "リスト"),
    ("번호 목록", "Numbered List", "编号列表", "番号付きリスト"),
    ("체크", "Checkbox", "复选框", "チェック"),
    ("완료", "Done", "完成", "完了"),
    ("Mermaid 뷰어", "Mermaid Viewer", "Mermaid 查看器", "Mermaid ビューアー"),
    ("포커스 모드", "Focus Mode", "专注模式", "集中モード"),
    # ---- 사이드바 ----
    ("📂 탐색기", "📂 Explorer", "📂 资源管理器", "📂 エクスプローラー"),
    ("📑 개요", "📑 Outline", "📑 大纲", "📑 アウトライン"),
    ("📚 예제", "📚 Examples", "📚 示例", "📚 サンプル"),
    ("📖 가이드", "📖 Guide", "📖 指南", "📖 ガイド"),
    ("탐색기", "Explorer", "资源管理器", "エクスプローラー"),
    ("폴더 열기", "Open Folder", "打开文件夹", "フォルダーを開く"),
    ("📑 문서 개요", "📑 Document Outline", "📑 文档大纲", "📑 ドキュメントのアウトライン"),
    ("📚 예제 템플릿", "📚 Example Templates", "📚 示例模板", "📚 サンプルテンプレート"),
    ("📝 에디터에 삽입", "📝 Insert into Editor", "📝 插入到编辑器", "📝 エディターに挿入"),
    ("📊 Mermaid 다이어그램", "📊 Mermaid Diagrams", "📊 Mermaid 图表", "📊 Mermaid ダイアグラム"),
    ("총 {count}종 다이어그램 지원", "{count} diagram types supported", "支持 {count} 种图表", "{count} 種類のダイアグラムに対応"),
    ("📖 마크다운 가이드", "📖 Markdown Guide", "📖 Markdown 指南", "📖 Markdown ガイド"),
    ("제목", "Heading", "标题", "見出し"),
    ("인라인 코드", "Inline Code", "行内代码", "インラインコード"),
    ("코드 블록", "Code Block", "代码块", "コードブロック"),
    ("체크리스트", "Checklist", "任务列表", "チェックリスト"),
    ("인용", "Quote", "引用", "引用"),
    ("표", "Table", "表格", "表"),
    ("수평선", "Horizontal Rule", "分隔线", "水平線"),
    ("**텍스트**", "**text**", "**文本**", "**テキスト**"),
    ("*텍스트*", "*text*", "*文本*", "*テキスト*"),
    ("~~텍스트~~", "~~text~~", "~~文本~~", "~~テキスト~~"),
    ("`코드`", "`code`", "`代码`", "`コード`"),
    ("```언어\\n코드\\n```", "```lang\\ncode\\n```", "```语言\\n代码\\n```", "```言語\\nコード\\n```"),
    ("[텍스트](URL)", "[text](URL)", "[文本](URL)", "[テキスト](URL)"),
    ("![설명](URL)", "![alt](URL)", "![描述](URL)", "![説明](URL)"),
    ("- 항목  또는  1. 항목", "- item  or  1. item", "- 项目  或  1. 项目", "- 項目  または  1. 項目"),
    ("- [ ] 할일  - [x] 완료", "- [ ] todo  - [x] done", "- [ ] 待办  - [x] 完成", "- [ ] 未完了  - [x] 完了"),
    ("> 인용문", "> quote", "> 引用文字", "> 引用文"),
    # ---- 에디터/상태 표시줄 ----
    ("마크다운을 입력하세요...\n\n💡 팁: Tab을 눌러 스니펫을 확장하세요",
     "Start writing Markdown...\n\n💡 Tip: press Tab to expand a snippet",
     "开始输入 Markdown...\n\n💡 提示: 按 Tab 展开代码片段",
     "Markdown を入力してください...\n\n💡 ヒント: Tab キーでスニペットを展開できます"),
    ("단어: 0", "Words: 0", "词数: 0", "単語: 0"),
    ("문자: 0", "Chars: 0", "字符: 0", "文字: 0"),
    ("읽기: ~1분", "Read: ~1 min", "阅读: ~1 分钟", "読了: ~1 分"),
    ("줄: 1, 열: 1", "Ln 1, Col 1", "行 1, 列 1", "行 1, 列 1"),
    ("단어: {count}", "Words: {count}", "词数: {count}", "単語: {count}"),
    ("문자: {count}", "Chars: {count}", "字符: {count}", "文字: {count}"),
    ("읽기: ~{minutes}분", "Read: ~{minutes} min", "阅读: ~{minutes} 分钟", "読了: ~{minutes} 分"),
    ("줄: {line}, 열: {column}", "Ln {line}, Col {column}", "行 {line}, 列 {column}", "行 {line}, 列 {column}"),
    ("{words}/{goal} 단어 ({progress}%)", "{words}/{goal} words ({progress}%)",
     "{words}/{goal} 词 ({progress}%)", "{words}/{goal} 単語 ({progress}%)"),
    ("동기 스크롤 켜짐", "Sync scroll on", "同步滚动已开启", "スクロール同期: オン"),
    ("동기 스크롤 꺼짐", "Sync scroll off", "同步滚动已关闭", "スクロール同期: オフ"),
    ("포커스 모드에서는 붙여넣기를 사용할 수 없습니다.", "Paste is disabled in focus mode.",
     "专注模式下无法粘贴。", "集中モードでは貼り付けできません。"),
    # ---- 파일 처리 ----
    ("마크다운 (*.md *.markdown *.txt);;모든 파일 (*)", "Markdown (*.md *.markdown *.txt);;All Files (*)",
     "Markdown (*.md *.markdown *.txt);;所有文件 (*)", "Markdown (*.md *.markdown *.txt);;すべてのファイル (*)"),
    ("마크다운 (*.md);;텍스트 (*.txt)", "Markdown (*.md);;Text (*.txt)",
     "Markdown (*.md);;文本 (*.txt)", "Markdown (*.md);;テキスト (*.txt)"),
    ("저장됨: {path}", "Saved: {path}", "已保存: {path}", "保存しました: {path}"),
    ("(제목 없음)", "(Untitled)", "(无标题)", "(無題)"),
    ("드래프트 복구", "Recover Draft", "恢复草稿", "下書きの復元"),
    ("이전 종료 시점의 미저장 작업이 있습니다.\n\n파일: {target}\n저장 시각: {saved_at}\n\n복구하시겠습니까?",
     "Unsaved work from your last session was found.\n\nFile: {target}\nSaved at: {saved_at}\n\nRecover it?",
     "发现上次会话中未保存的内容。\n\n文件: {target}\n保存时间: {saved_at}\n\n是否恢复?",
     "前回のセッションで保存されていない作業があります。\n\nファイル: {target}\n保存日時: {saved_at}\n\n復元しますか?"),
    ("드래프트를 복구했습니다", "Draft recovered", "草稿已恢复", "下書きを復元しました"),
    ("변경사항을 저장하시겠습니까?", "Save changes?", "是否保存更改?", "変更を保存しますか?"),
    ("외부 변경 감지", "File Changed on Disk", "检测到外部更改", "外部での変更を検出"),
    ("현재 파일이 외부에서 변경되었습니다.", "The current file was modified outside the editor.",
     "当前文件已被外部程序修改。", "現在のファイルが外部で変更されました。"),
    ("새로고침하면 현재 편집 내용이 사라집니다. 다시 읽어올까요?",
     "Reloading will discard your current edits. Reload the file?",
     "重新加载将丢弃当前编辑内容。是否重新加载?",
     "再読み込みすると現在の編集内容は失われます。再読み込みしますか?"),
    ("다시 읽어올까요?", "Reload the file?", "是否重新加载?", "再読み込みしますか?"),
    ("이대로 유지", "Keep Mine", "保留当前内容", "このまま保持"),
    ("외부 변경을 무시하고 현재 내용을 유지합니다.", "Ignoring external changes and keeping your content.",
     "已忽略外部更改并保留当前内容。", "外部の変更を無視して現在の内容を保持します。"),
    ("열려있는 파일이 없습니다.", "No file is open.", "没有打开的文件。", "開いているファイルがありません。"),
    ("현재 내용을 버리고 파일을 다시 불러올까요?", "Discard current content and reload the file?",
     "放弃当前内容并重新加载文件?", "現在の内容を破棄してファイルを再読み込みしますか?"),
    ("새로고침 완료", "Reloaded", "重新加载完成", "再読み込みしました"),
    ("백업 생성: {path}", "Backup created: {path}", "已创建备份: {path}", "バックアップを作成しました: {path}"),
    ("오류", "Error", "错误", "エラー"),
    ("알림", "Notice", "提示", "お知らせ"),
    # ---- 내보내기 ----
    ("PDF 내보내기", "Export PDF", "导出 PDF", "PDF をエクスポート"),
    ("HTML 내보내기", "Export HTML", "导出 HTML", "HTML をエクスポート"),
    ("내보냄: {path}", "Exported: {path}", "已导出: {path}", "エクスポートしました: {path}"),
    ("PDF 를 저장하지 못했습니다:\n{path}", "Could not save the PDF:\n{path}",
     "无法保存 PDF:\n{path}", "PDF を保存できませんでした:\n{path}"),
    ("인쇄 기능을 사용하려면 PyQt6-PrintSupport가 필요합니다.", "Printing requires PyQt6-PrintSupport.",
     "打印功能需要 PyQt6-PrintSupport。", "印刷には PyQt6-PrintSupport が必要です。"),
    # ---- 설정/도구 ----
    ("언어 설정이 저장되었습니다. 앱을 다시 시작하면 적용됩니다.",
     "Language saved. Restart the app to apply it.",
     "语言设置已保存。重新启动应用后生效。",
     "言語設定を保存しました。アプリを再起動すると反映されます。"),
    ("커스텀 CSS 선택", "Choose Custom CSS", "选择自定义 CSS", "カスタム CSS を選択"),
    ("CSS 적용됨: {path}", "CSS applied: {path}", "已应用 CSS: {path}", "CSS を適用しました: {path}"),
    ("단어 목표", "Word Goal", "字数目标", "単語数の目標"),
    ("목표 단어 수 (0=비활성화):", "Target word count (0 = off):", "目标字数 (0 = 关闭):", "目標単語数 (0 = 無効):"),
    ("표 정렬 완료", "Tables formatted", "表格已格式化", "表を整形しました"),
    ("🔍 Mermaid 뷰어로 열기 (#{number})", "🔍 Open in Mermaid Viewer (#{number})",
     "🔍 在 Mermaid 查看器中打开 (#{number})", "🔍 Mermaid ビューアーで開く (#{number})"),
    ("📋 차트 코드 복사", "📋 Copy Diagram Code", "📋 复制图表代码", "📋 ダイアグラムのコードをコピー"),
    ("이미지 자동 저장은 현재 문서가 저장된 위치를 기준으로 동작합니다.\n먼저 문서를 저장한 뒤 다시 끌어다 놓아주세요.",
     "Dropped images are copied next to the current document.\nPlease save the document first, then drop the images again.",
     "拖入的图片会复制到当前文档所在位置。\n请先保存文档，然后重新拖入图片。",
     "ドロップした画像は現在のドキュメントの保存場所にコピーされます。\n先にドキュメントを保存してから、もう一度ドロップしてください。"),
    ("assets 폴더 생성 실패: {error}", "Could not create the assets folder: {error}",
     "无法创建 assets 文件夹: {error}", "assets フォルダーを作成できませんでした: {error}"),
    ("이미지 복사 실패: {error}", "Could not copy the image: {error}", "复制图片失败: {error}", "画像をコピーできませんでした: {error}"),
    ("이미지 {count}개 삽입", "Inserted {count} image(s)", "已插入 {count} 张图片", "画像を {count} 件挿入しました"),
    # ---- 정보/단축키 ----
    ("프로페셔널 마크다운 에디터", "Professional Markdown Editor", "专业 Markdown 编辑器", "プロフェッショナル Markdown エディター"),
    ("주요 기능:", "Key features:", "主要功能:", "主な機能:"),
    ("실시간 미리보기", "Live preview", "实时预览", "リアルタイムプレビュー"),
    ("Mermaid 다이어그램 {count}종 지원", "{count} Mermaid diagram types",
     "支持 {count} 种 Mermaid 图表", "{count} 種類の Mermaid ダイアグラム"),
    ("PDF · HTML 내보내기", "PDF · HTML export", "PDF · HTML 导出", "PDF · HTML エクスポート"),
    ("문서 개요 & 통계", "Outline & statistics", "大纲与统计", "アウトラインと統計"),
    ("스니펫 관리", "Snippet Manager", "代码片段管理", "スニペットの管理"),
    ("번들 라이브러리", "Bundled libraries", "内置库", "同梱ライブラリ"),
    ("(오프라인 동작 보장):", "(works fully offline):", "(完全离线可用):", "(完全オフライン対応):"),
    (_SHORTCUTS_KO, _SHORTCUTS_EN, _SHORTCUTS_ZH, _SHORTCUTS_JA),
    # ---- 다이얼로그: 테이블/링크/이미지 ----
    ("테이블 삽입", "Insert Table", "插入表格", "表を挿入"),
    ("행:", "Rows:", "行:", "行:"),
    ("열:", "Columns:", "列:", "列:"),
    ("헤더 포함", "Include header", "包含表头", "ヘッダーを含める"),
    ("왼쪽 정렬", "Align left", "左对齐", "左揃え"),
    ("가운데 정렬", "Align center", "居中", "中央揃え"),
    ("오른쪽 정렬", "Align right", "右对齐", "右揃え"),
    ("헤더{n}", "Header{n}", "表头{n}", "見出し{n}"),
    ("링크 삽입", "Insert Link", "插入链接", "リンクを挿入"),
    ("표시 텍스트:", "Text:", "显示文本:", "表示テキスト:"),
    ("제목 (선택):", "Title (optional):", "标题 (可选):", "タイトル (任意):"),
    ("마우스 오버시 표시", "Shown on hover", "鼠标悬停时显示", "マウスオーバー時に表示"),
    ("이미지 삽입", "Insert Image", "插入图片", "画像を挿入"),
    ("대체 텍스트:", "Alt text:", "替代文本:", "代替テキスト:"),
    ("경로/URL:", "Path/URL:", "路径/URL:", "パス/URL:"),
    ("찾기", "Browse", "浏览", "参照"),
    ("크기 (선택):", "Size (optional):", "尺寸 (可选):", "サイズ (任意):"),
    ("자동", "Auto", "自动", "自動"),
    ("너비:", "Width:", "宽度:", "幅:"),
    ("높이:", "Height:", "高度:", "高さ:"),
    ("이미지 선택", "Choose Image", "选择图片", "画像を選択"),
    ("이미지 (*.png *.jpg *.jpeg *.gif *.svg *.webp)", "Images (*.png *.jpg *.jpeg *.gif *.svg *.webp)",
     "图片 (*.png *.jpg *.jpeg *.gif *.svg *.webp)", "画像 (*.png *.jpg *.jpeg *.gif *.svg *.webp)"),
    ("검색...", "Search...", "搜索...", "検索..."),
    # ---- 다이얼로그: 스니펫/찾기 ----
    ("트리거:", "Trigger:", "触发词:", "トリガー:"),
    ("내용:", "Content:", "内容:", "内容:"),
    ("삭제", "Delete", "删除", "削除"),
    ("새로 만들기", "New", "新建", "新規作成"),
    ("닫기", "Close", "关闭", "閉じる"),
    ("찾기/바꾸기", "Find/Replace", "查找/替换", "検索/置換"),
    ("찾기:", "Find:", "查找:", "検索:"),
    ("바꾸기:", "Replace:", "替换:", "置換:"),
    ("대소문자 구분", "Match case", "区分大小写", "大文字と小文字を区別"),
    ("전체 단어만", "Whole words", "全字匹配", "単語単位"),
    ("정규식", "Regex", "正则表达式", "正規表現"),
    ("다음 찾기", "Find Next", "查找下一个", "次を検索"),
    ("이전 찾기", "Find Previous", "查找上一个", "前を検索"),
    ("바꾸기", "Replace", "替换", "置換"),
    ("모두 바꾸기", "Replace All", "全部替换", "すべて置換"),
    ("찾음", "Found", "已找到", "見つかりました"),
    ("결과 없음", "No results", "无结果", "見つかりません"),
    ("{count}개 바꿈", "Replaced {count}", "已替换 {count} 处", "{count} 件置換しました"),
    # ---- 다이얼로그: 통계 ----
    ("문서 통계", "Document Statistics", "文档统计", "ドキュメント統計"),
    ("기본 통계", "Basics", "基本统计", "基本統計"),
    ("줄 수", "Lines", "行数", "行数"),
    ("단어 수", "Words", "词数", "単語数"),
    ("문자 수 (공백 포함)", "Characters (with spaces)", "字符数 (含空格)", "文字数 (空白を含む)"),
    ("문자 수 (공백 제외)", "Characters (no spaces)", "字符数 (不含空格)", "文字数 (空白を除く)"),
    ("문단 수", "Paragraphs", "段落数", "段落数"),
    ("예상 읽기 시간", "Estimated reading time", "预计阅读时间", "推定読了時間"),
    ("{minutes}분", "{minutes} min", "{minutes} 分钟", "{minutes} 分"),
    ("마크다운 요소", "Markdown elements", "Markdown 元素", "Markdown 要素"),
    # ---- Mermaid 뷰어 ----
    ("Mermaid 다이어그램 뷰어", "Mermaid Diagram Viewer", "Mermaid 图表查看器", "Mermaid ダイアグラムビューアー"),
    ("이전", "Previous", "上一个", "前へ"),
    ("다음", "Next", "下一个", "次へ"),
    ("📐 맞춤", "📐 Fit", "📐 适应", "📐 フィット"),
    ("화면에 맞춤", "Fit to window", "适应窗口", "ウィンドウに合わせる"),
    ("실제 크기", "Actual size", "实际大小", "実際のサイズ"),
    ("⛶ 전체 화면", "⛶ Full Screen", "⛶ 全屏", "⛶ 全画面"),
    ("⛶ 창 모드", "⛶ Windowed", "⛶ 窗口模式", "⛶ ウィンドウ表示"),
    ("고해상도 PNG", "High-resolution PNG", "高分辨率 PNG", "高解像度 PNG"),
    ("SVG 저장", "Save SVG", "保存 SVG", "SVG を保存"),
    ("PNG 저장", "Save PNG", "保存 PNG", "PNG を保存"),
    ("저장 완료: {path}", "Saved: {path}", "已保存: {path}", "保存しました: {path}"),
    ("⛶ 전체보기", "⛶ Expand", "⛶ 全屏查看", "⛶ 拡大表示"),
    ("전체 화면 뷰어로 열기", "Open in full-screen viewer", "在全屏查看器中打开", "全画面ビューアーで開く"),
    # ---- Mermaid 예제 이름 ----
    ("플로우차트 (Flowchart)", "Flowchart", "流程图", "フローチャート"),
    ("플로우차트 (좌→우)", "Flowchart (left → right)", "流程图 (从左到右)", "フローチャート (左→右)"),
    ("시퀀스 다이어그램", "Sequence Diagram", "时序图", "シーケンス図"),
    ("클래스 다이어그램", "Class Diagram", "类图", "クラス図"),
    ("상태 다이어그램", "State Diagram", "状态图", "状態遷移図"),
    ("ER 다이어그램", "ER Diagram", "ER 图", "ER 図"),
    ("간트 차트", "Gantt Chart", "甘特图", "ガントチャート"),
    ("파이 차트", "Pie Chart", "饼图", "円グラフ"),
    ("마인드맵", "Mind Map", "思维导图", "マインドマップ"),
    ("Git 그래프", "Git Graph", "Git 图", "Git グラフ"),
    ("사용자 여정", "User Journey", "用户旅程图", "ユーザージャーニー"),
    ("사분면 차트", "Quadrant Chart", "象限图", "4 象限チャート"),
    ("요구사항 다이어그램", "Requirement Diagram", "需求图", "要求図"),
    ("타임라인", "Timeline", "时间线", "タイムライン"),
    ("생키 다이어그램", "Sankey Diagram", "桑基图", "サンキー図"),
    ("XY 차트", "XY Chart", "XY 图表", "XY チャート"),
    ("블록 다이어그램", "Block Diagram", "块图", "ブロック図"),
    ("C4 컨텍스트", "C4 Context", "C4 上下文图", "C4 コンテキスト図"),
    # ---- 문서 템플릿 이름 ----
    ("기본 문서", "Basic Document", "基础文档", "基本ドキュメント"),
    ("README 템플릿", "README Template", "README 模板", "README テンプレート"),
    ("회의록", "Meeting Notes", "会议记录", "議事録"),
    ("기술 문서", "API Documentation", "技术文档", "技術ドキュメント"),
    ("블로그 포스트", "Blog Post", "博客文章", "ブログ記事"),
    # ---- 자동완성/스니펫 자리표시 ----
    ("**굵게**", "**bold**", "**粗体**", "**太字**"),
    ("*기울임*", "*italic*", "*斜体*", "*斜体*"),
    ("~~취소선~~", "~~strikethrough~~", "~~删除线~~", "~~取り消し線~~"),
    ("[링크](url)", "[link](url)", "[链接](url)", "[リンク](url)"),
    ("![이미지](url)", "![image](url)", "![图片](url)", "![画像](url)"),
    ("| 헤더 |\n|---|\n| 내용 |", "| Header |\n|---|\n| Content |", "| 表头 |\n|---|\n| 内容 |", "| 見出し |\n|---|\n| 内容 |"),
    ("| 헤더1 | 헤더2 |\n|-------|-------|\n| 내용1 | 내용2 |",
     "| Header1 | Header2 |\n|-------|-------|\n| Cell1 | Cell2 |",
     "| 表头1 | 表头2 |\n|-------|-------|\n| 内容1 | 内容2 |",
     "| 見出し1 | 見出し2 |\n|-------|-------|\n| 内容1 | 内容2 |"),
    ("| 헤더1 | 헤더2 | 헤더3 |\n|-------|-------|-------|\n| 내용1 | 내용2 | 내용3 |",
     "| Header1 | Header2 | Header3 |\n|-------|-------|-------|\n| Cell1 | Cell2 | Cell3 |",
     "| 表头1 | 表头2 | 表头3 |\n|-------|-------|-------|\n| 内容1 | 内容2 | 内容3 |",
     "| 見出し1 | 見出し2 | 見出し3 |\n|-------|-------|-------|\n| 内容1 | 内容2 | 内容3 |"),
    # ---- 이모지 분류 ----
    ("표정", "Faces", "表情", "表情"),
    ("제스처", "Gestures", "手势", "ジェスチャー"),
    ("심볼", "Symbols", "符号", "記号"),
    ("객체", "Objects", "物品", "オブジェクト"),
    ("화살표", "Arrows", "箭头", "矢印"),
    # ---- Pro 애드온 (무료 + Pro 전환) ----
    ("💎 Nebula Note Pro...", "💎 Nebula Note Pro...", "💎 Nebula Note Pro...", "💎 Nebula Note Pro..."),
    ("구매 복원", "Restore purchase", "恢复购买", "購入を復元"),
    ("Nebula Note Pro 로 업그레이드", "Upgrade to Nebula Note Pro", "升级到 Nebula Note Pro", "Nebula Note Pro にアップグレード"),
    ("{feature} — Pro 기능입니다", "{feature} is a Pro feature", "{feature} 是 Pro 功能", "{feature} は Pro 機能です"),
    ("Pro 가 활성화되어 있습니다", "Pro is active", "Pro 已激活", "Pro は有効です"),
    ("한 번 구매하면 평생 사용 · 구독 없음 · 같은 Microsoft 계정의 PC 에서 사용",
     "Buy once, use forever · No subscription · Works on PCs signed in with the same Microsoft account",
     "一次购买，终身使用 · 无需订阅 · 同一 Microsoft 帐户的电脑均可使用",
     "一度の購入でずっと使える · サブスクなし · 同じ Microsoft アカウントの PC で使用可能"),
    ("Pro 에서 풀리는 기능", "Unlocked with Pro", "Pro 解锁的功能", "Pro で使える機能"),
    ("무료로 계속 사용: {items}", "Free forever: {items}", "永久免费：{items}", "ずっと無料: {items}"),
    ("Pro 잠금 해제", "Unlock Pro", "解锁 Pro", "Pro を解除"),
    ("Pro 잠금 해제 · {price}", "Unlock Pro · {price}", "解锁 Pro · {price}", "Pro を解除 · {price}"),
    ("나중에", "Not now", "以后再说", "後で"),
    ("가격 확인 중…", "Checking price…", "正在获取价格…", "価格を確認中…"),
    ("일회성 구매", "One-time purchase", "一次性购买", "買い切り"),
    ("Microsoft Store 결제 창을 여는 중…", "Opening Microsoft Store checkout…", "正在打开 Microsoft Store 付款窗口…", "Microsoft Store の購入画面を開いています…"),
    ("구매 내역을 확인하는 중…", "Checking your purchases…", "正在检查购买记录…", "購入履歴を確認しています…"),
    ("지금은 Pro 를 구매할 수 없습니다. 인터넷 연결을 확인하고 잠시 후 다시 시도하세요.",
     "Pro can't be purchased right now. Check your internet connection and try again later.",
     "目前无法购买 Pro。请检查网络连接后稍后重试。",
     "現在 Pro を購入できません。インターネット接続を確認して、しばらくしてからもう一度お試しください。"),
    ("구매를 완료하지 못했습니다. 잠시 후 다시 시도하세요.", "The purchase couldn't be completed. Please try again later.", "未能完成购买。请稍后重试。", "購入を完了できませんでした。しばらくしてからもう一度お試しください。"),
    ("이 Microsoft 계정에서 Pro 구매 내역을 찾지 못했습니다.", "No Pro purchase was found for this Microsoft account.", "未在此 Microsoft 帐户中找到 Pro 购买记录。", "この Microsoft アカウントに Pro の購入履歴が見つかりませんでした。"),
    ("Nebula Note Pro 가 활성화되었습니다. 감사합니다!", "Nebula Note Pro is now active. Thank you!", "Nebula Note Pro 已激活。谢谢！", "Nebula Note Pro が有効になりました。ありがとうございます！"),
    ("라이선스: {status}", "License: {status}", "许可证：{status}", "ライセンス: {status}"),
    ("무료", "Free", "免费", "無料"),
    ("Pro (평생 이용권)", "Pro (lifetime)", "Pro（终身）", "Pro（買い切り）"),
    ("Pro (개발 실행)", "Pro (developer build)", "Pro（开发版本）", "Pro（開発ビルド）"),
    ("원클릭 PDF 내보내기", "One-click PDF export", "一键导出 PDF", "ワンクリック PDF 書き出し"),
    ("인쇄 / 인쇄 미리보기", "Print / print preview", "打印 / 打印预览", "印刷 / 印刷プレビュー"),
    ("Mermaid 다이어그램 SVG·PNG 저장", "Save Mermaid diagrams as SVG/PNG", "将 Mermaid 图表保存为 SVG/PNG", "Mermaid 図を SVG・PNG で保存"),
    ("커스텀 CSS 미리보기 테마", "Custom CSS preview themes", "自定义 CSS 预览主题", "カスタム CSS プレビューテーマ"),
    ("나만의 스니펫 관리", "Manage your own snippets", "管理自定义代码片段", "自分のスニペット管理"),
    ("문서 정리 도구 (표 정렬·줄 정렬·빈 줄 제거)", "Cleanup tools (format tables, sort lines, remove blank lines)", "整理工具（表格对齐、行排序、删除空行）", "整理ツール（表の整形・行の並べ替え・空行の削除）"),
    ("편집 · 실시간 미리보기", "Editing · live preview", "编辑 · 实时预览", "編集 · リアルタイムプレビュー"),
    ("Mermaid 다이어그램 · 수식 렌더링", "Mermaid diagrams · math rendering", "Mermaid 图表 · 公式渲染", "Mermaid 図 · 数式レンダリング"),
    ("자동 저장 · 백업", "Auto-save · backups", "自动保存 · 备份", "自動保存 · バックアップ"),
]

_LANG_COLUMNS = ("en", "zh", "ja")


def _build(rows):
    catalogs = {lang: {} for lang in _LANG_COLUMNS}
    for row in rows:
        source, *translated = row
        if len(translated) != len(_LANG_COLUMNS):
            raise ValueError(f"번역 열 개수 불일치: {source!r}")
        for lang, text in zip(_LANG_COLUMNS, translated):
            if source in catalogs[lang]:
                raise ValueError(f"중복 원문: {source!r}")
            catalogs[lang][source] = text
    return catalogs


TRANSLATIONS = _build(_ROWS)
