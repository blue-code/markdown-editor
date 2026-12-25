# 언어별 촬영용 문서. 실제로 쓸 법한 업무 문서로 채운다(더미 글자 금지).
FLOW='''```mermaid
flowchart LR
    A[{0}] --> B{{{1}}}
    B -->|{4}| D[{5}]
    B -->|{2}| C[{3}]
    C --> E([{6}])
    D --> A
```'''
SEQ='''```mermaid
sequenceDiagram
    participant A as {0}
    participant B as {1}
    participant C as {2}
    A->>B: {3}
    B->>C: {4}
    C-->>B: {5}
    B-->>A: {6}
```'''
GANTT='''```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %m/%d
    section {0}
    {1} :done, a1, 2026-01-05, 7d
    {2} :active, a2, after a1, 6d
    section {3}
    {4} :b1, 2026-01-12, 10d
    {5} :b2, after b1, 5d
```'''
MIND='''```mermaid
mindmap
  root(({0}))
    {1}
      {2}
      {3}
    {4}
      {5}
      {6}
    {7}
      {8}
      {9}
```'''
PY='''```python
def total(items, tax=0.1):
    subtotal = sum(i.price * i.qty for i in items)
    return round(subtotal * (1 + tax), 2)
```'''
M1=r'$$ \hat{y} = \beta_0 + \beta_1 x, \qquad \beta_1 = \frac{\sum_i (x_i-\bar{x})(y_i-\bar{y})}{\sum_i (x_i-\bar{x})^2} $$'
M2=r'$$ R^2 = 1 - \frac{\sum_i (y_i-\hat{y}_i)^2}{\sum_i (y_i-\bar{y})^2} $$'
def T(h,*rows):
    return '\n'.join(['| '+' | '.join(h)+' |','|'+'---|'*len(h)]+['| '+' | '.join(r)+' |' for r in rows])
D={}
D['en']=dict(
 cap=['Write Markdown. See diagrams instantly.','Open any .md file and read it properly','LaTeX math, right next to your notes','Dark mode with a live outline'],
 sub=['Editor and live preview side by side','Tables, code and charts rendered from plain text','Equations render offline, with nothing to install','Jump to any heading while you write'],
 files=['checkout-design.md','weekly-meeting.md','regression-notes.md','launch-plan.md','README.md'],
 docs=['# Checkout design\n\nHow an order moves from the cart to shipping.\n\n## Order flow\n\n'+FLOW.format('Cart','Payment','Approved','Reserve stock','Declined','Show error','Ship order')+'\n\n## Payment request\n\n'+SEQ.format('Web app','Order API','Payments','Place order','Charge card','Approved','Order confirmed')+'\n',
 '# Weekly meeting\n\n**Goal:** ship the new checkout by the end of January.\n\n## Decisions\n\n'+T(['Topic','Owner','Due'],['Payment retry','Emma','Jan 9'],['Tax rounding','Liam','Jan 12'],['Release notes','Noah','Jan 23'])+'\n\n## Schedule\n\n'+GANTT.format('Design','Wireframes','Review','Build','Checkout','Testing')+'\n\n## Tax fix\n\n'+PY+'\n',
 '# Regression notes\n\nDoes study time predict the exam score?\n\n## Model\n\n'+M1+'\n\n## Goodness of fit\n\n'+M2+'\n\n## Result\n\n'+T(['Value','Estimate','Meaning'],['$\\beta_0$','52.1','score with no study'],['$\\beta_1$','4.3','points per hour'],['$R^2$','0.81','share explained'])+'\n',
 '# Launch plan\n\nEverything to finish before launch day.\n\n## Overview\n\n'+MIND.format('Launch','Product','Checkout','Help pages','Marketing','Blog post','Email','Support','FAQ','Reply guide')+'\n\n## Product\n\nCheckout is ready for testing.\n\n## Marketing\n\n- Publish the blog post on Monday\n- Send the email on Tuesday\n\n## Support\n\n- Add refund questions to the FAQ\n'])
D['ko']=dict(
 cap=['마크다운을 쓰면 다이어그램이 바로 보입니다','.md 파일을 열어 보기 좋게 읽으세요','수식도 글 옆에서 바로 확인하세요','개요를 보며 쓰는 다크 모드'],
 sub=['편집기와 실시간 미리보기를 나란히','표, 코드, 일정표까지 글자만으로 완성','LaTeX 수식을 인터넷 없이 표시','제목을 눌러 원하는 곳으로 바로 이동'],
 files=['주문-설계.md','주간-회의록.md','회귀분석-정리.md','출시-계획.md','README.md'],
 docs=['# 주문 결제 설계\n\n장바구니에서 배송까지 주문이 흘러가는 순서.\n\n## 주문 흐름\n\n'+FLOW.format('장바구니','결제','승인','재고 확보','거절','오류 안내','배송 시작')+'\n\n## 결제 요청\n\n'+SEQ.format('웹 앱','주문 API','결제사','주문하기','카드 결제 요청','승인','주문 완료')+'\n',
 '# 주간 회의록\n\n**목표:** 1월 말까지 새 결제 화면을 출시한다.\n\n## 결정 사항\n\n'+T(['안건','담당','기한'],['결제 재시도','김민지','1월 9일'],['세금 반올림','이준호','1월 12일'],['출시 노트','박서연','1월 23일'])+'\n\n## 일정\n\n'+GANTT.format('디자인','화면 설계','검토','개발','결제 화면','테스트')+'\n\n## 세금 계산 수정\n\n'+PY+'\n',
 '# 회귀분석 정리\n\n공부 시간으로 시험 점수를 예측할 수 있을까?\n\n## 모형\n\n'+M1+'\n\n## 설명력\n\n'+M2+'\n\n## 결과\n\n'+T(['값','추정치','의미'],['$\\beta_0$','52.1','공부하지 않았을 때 점수'],['$\\beta_1$','4.3','1시간당 오르는 점수'],['$R^2$','0.81','설명되는 비율'])+'\n',
 '# 출시 계획\n\n출시일 전에 끝낼 일을 모았다.\n\n## 한눈에 보기\n\n'+MIND.format('출시','제품','결제 화면','도움말','홍보','블로그 글','이메일','고객 지원','자주 묻는 질문','답변 안내')+'\n\n## 제품\n\n결제 화면은 테스트할 준비가 됐다.\n\n## 홍보\n\n- 월요일에 블로그 글 올리기\n- 화요일에 이메일 보내기\n\n## 고객 지원\n\n- 환불 질문을 도움말에 추가\n'])
D['ja']=dict(
 cap=['Markdown を書くと、図がすぐ見える','.md ファイルを開いて、きれいに読む','数式も文章のすぐ隣で確認','アウトラインを見ながら書くダークモード'],
 sub=['エディターとリアルタイムプレビューを横並びに','表もコードも日程表も、テキストだけで完成','LaTeX 数式をオフラインで表示','見出しをクリックして、すぐに移動'],
 files=['注文設計.md','週次議事録.md','回帰分析メモ.md','公開計画.md','README.md'],
 docs=['# 注文と決済の設計\n\nカートから発送までの注文の流れ。\n\n## 注文の流れ\n\n'+FLOW.format('カート','決済','承認','在庫確保','拒否','エラー表示','発送')+'\n\n## 決済リクエスト\n\n'+SEQ.format('Web アプリ','注文 API','決済会社','注文する','カード決済','承認','注文完了')+'\n',
 '# 週次議事録\n\n**目標：** 1 月末までに新しい決済画面を公開する。\n\n## 決定事項\n\n'+T(['議題','担当','期限'],['決済の再試行','佐藤','1月9日'],['税の端数処理','鈴木','1月12日'],['リリースノート','田中','1月23日'])+'\n\n## 日程\n\n'+GANTT.format('デザイン','画面設計','確認','開発','決済画面','テスト')+'\n\n## 税計算の修正\n\n'+PY+'\n',
 '# 回帰分析メモ\n\n勉強時間から試験の点数を予測できるか？\n\n## モデル\n\n'+M1+'\n\n## 当てはまりの良さ\n\n'+M2+'\n\n## 結果\n\n'+T(['値','推定値','意味'],['$\\beta_0$','52.1','勉強しない場合の点数'],['$\\beta_1$','4.3','1 時間あたりの上昇'],['$R^2$','0.81','説明できる割合'])+'\n',
 '# 公開計画\n\n公開日までに終える作業のまとめ。\n\n## 全体像\n\n'+MIND.format('公開','製品','決済画面','ヘルプ','広報','ブログ','メール','サポート','よくある質問','返信ガイド')+'\n\n## 製品\n\n決済画面はテストの準備ができた。\n\n## 広報\n\n- 月曜日にブログを公開\n- 火曜日にメールを送信\n\n## サポート\n\n- 返金の質問をヘルプに追加\n'])
D['zh']=dict(
 cap=['编写 Markdown，图表即时呈现','打开 .md 文件，清晰阅读','数学公式，就在文字旁边','带实时大纲的深色模式'],
 sub=['编辑器与实时预览并排显示','表格、代码和日程图，纯文本即可完成','离线渲染 LaTeX 公式','点击标题，立即跳转'],
 files=['订单设计.md','每周会议.md','回归分析笔记.md','发布计划.md','README.md'],
 docs=['# 订单与支付设计\n\n订单从购物车到发货的过程。\n\n## 订单流程\n\n'+FLOW.format('购物车','支付','通过','锁定库存','拒绝','提示错误','发货')+'\n\n## 支付请求\n\n'+SEQ.format('网页应用','订单 API','支付平台','提交订单','请求扣款','通过','订单完成')+'\n',
 '# 每周会议\n\n**目标：** 一月底前上线新的支付页面。\n\n## 决定事项\n\n'+T(['议题','负责人','截止'],['支付重试','王芳','1月9日'],['税额取整','李强','1月12日'],['发布说明','张敏','1月23日'])+'\n\n## 日程\n\n'+GANTT.format('设计','页面设计','评审','开发','支付页面','测试')+'\n\n## 税额计算修正\n\n'+PY+'\n',
 '# 回归分析笔记\n\n学习时间能预测考试分数吗？\n\n## 模型\n\n'+M1+'\n\n## 拟合优度\n\n'+M2+'\n\n## 结果\n\n'+T(['参数','估计值','含义'],['$\\beta_0$','52.1','不学习时的分数'],['$\\beta_1$','4.3','每小时提高的分数'],['$R^2$','0.81','可解释的比例'])+'\n',
 '# 发布计划\n\n发布日之前要完成的事项。\n\n## 总览\n\n'+MIND.format('发布','产品','支付页面','帮助文档','宣传','博客文章','邮件','客服','常见问题','回复指南')+'\n\n## 产品\n\n支付页面已可以开始测试。\n\n## 宣传\n\n- 周一发布博客文章\n- 周二发送邮件\n\n## 客服\n\n- 在常见问题中补充退款说明\n'])
