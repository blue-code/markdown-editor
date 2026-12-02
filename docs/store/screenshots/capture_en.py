# Nebula Note 스토어용 영어 스크린샷을 실제 앱 창에서 찍는다.
# 사용자 설정(~/.markdownpro_*)을 건드리지 않게 USERPROFILE/HOME을 이 폴더의 home으로 돌린 뒤 실행한다.
# 화면 캡처(grabWindow)는 위에 뜬 다른 창까지 찍혀 개인 정보가 섞인다. 위젯 grab()으로 앱 창 내용만 찍는다.
# 사용: venv\Scripts\python.exe capture.py <repo> <outdir>
import os
import sys
import time

REPO, OUT = sys.argv[1], sys.argv[2]
sys.path.insert(0, REPO)
os.chdir(REPO)

from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QApplication

import markdown_editor as me
from i18n import set_language
install_qt_translator = me.install_qt_translator

DOC_MAIN = """# Release Plan

Plan the launch with diagrams that live next to your notes.

## Flow

```mermaid
flowchart LR
    A[Write spec] --> B{Review}
    B -->|Approved| C[Build]
    B -->|Changes| A
    C --> D[Test]
    D --> E[Ship]
```

## Handoff

```mermaid
sequenceDiagram
    participant PM
    participant Dev
    participant QA
    PM->>Dev: Final spec
    Dev->>QA: Build 1.4
    QA-->>Dev: 2 bugs
    Dev->>QA: Build 1.4.1
    QA-->>PM: Ready to ship
```
"""

DOC_MATH = """# Signal Notes

## Fourier transform

$$
\\hat{f}(\\xi) = \\int_{-\\infty}^{\\infty} f(x)\\, e^{-2\\pi i x \\xi}\\, dx
$$

## Gaussian

$$
f(x) = \\frac{1}{\\sigma\\sqrt{2\\pi}} \\exp\\left(-\\frac{(x-\\mu)^2}{2\\sigma^2}\\right)
$$

Inline math works too: $E = mc^2$ and $a^2 + b^2 = c^2$.

| Symbol | Meaning |
|---|---|
| $\\mu$ | mean |
| $\\sigma$ | standard deviation |
"""

DOC_GALLERY = """# Project Overview

```mermaid
gantt
    title Q1 Roadmap
    dateFormat YYYY-MM-DD
    section Design
    Wireframes :a1, 2026-01-05, 10d
    UI kit     :a2, after a1, 7d
    section Build
    Editor     :b1, 2026-01-15, 20d
    Export     :b2, after b1, 10d
```

```mermaid
pie title Time spent
    "Writing" : 45
    "Diagrams" : 30
    "Review" : 25
```

```mermaid
mindmap
  root((Nebula Note))
    Markdown
      Live preview
      Outline
    Diagrams
      Flowchart
      Sequence
      Gantt
    Export
      PDF
      HTML
```
"""

SHOTS = []


def main():
    app = QApplication(sys.argv)
    set_language("en")
    install_qt_translator(app, "en")
    w = me.MarkdownEditor()
    # 촬영용: Pro 잠금 대화상자를 띄우지 않는다(사용자 설정·라이선스 파일은 바꾸지 않음)
    w.require_pro = lambda feature: True
    w.resize(1600, 900)
    w.move(40, 20)
    w.show()
    screen = app.primaryScreen()

    def snap(name, target=None):
        target = target or w
        app.processEvents()
        pix = target.grab()  # 다른 창이 겹쳐도 앱 창만 찍히도록 위젯 렌더링으로 찍는다
        path = os.path.join(OUT, name)
        pix.save(path, "PNG")
        print("saved", path, pix.width(), pix.height(), flush=True)

    steps = []

    def set_doc(text, side_tab=None):
        def f():
            w.editor.setPlainText(text)
            w.is_modified = False
            if side_tab is not None:
                w.side_panel.setCurrentIndex(side_tab)
            w.update_preview()
        return f

    steps += [(set_doc(DOC_MAIN, 1), 6000), (lambda: snap("01-live-preview.png"), 500)]

    def open_viewer():
        w.open_mermaid_viewer_at(0)
        v = w.mermaid_viewer
        v.resize(1600, 900)
        v.move(40, 20)
    steps += [(open_viewer, 6000), (lambda: snap("02-diagram-viewer.png", w.mermaid_viewer), 500), (lambda: w.mermaid_viewer.close(), 800)]

    steps += [(set_doc(DOC_MATH, 1), 7000), (lambda: snap("03-math.png"), 500)]

    def dark():
        w.toggle_dark_mode()
        w.side_panel.setCurrentIndex(1)  # 탐색기는 저장소 파일 목록이 보여서 개요로
    steps += [(set_doc(DOC_MAIN, 1), 1500), (dark, 6000), (lambda: snap("04-dark-outline.png"), 500)]

    def light_gallery():
        w.toggle_dark_mode()
        set_doc(DOC_GALLERY, 3)()
    steps += [(light_gallery, 7000), (lambda: snap("05-diagram-gallery.png"), 500)]

    def focus():
        set_doc(DOC_MAIN)()
        w.toggle_focus_mode()
    steps += [(focus, 6000), (lambda: snap("06-focus-mode.png"), 500)]

    def finish():
        if w.focus_mode:
            w.toggle_focus_mode()
        w.is_modified = False
        app.quit()
    steps += [(finish, 100)]

    def run(i=0):
        if i >= len(steps):
            return
        fn, delay = steps[i]
        try:
            fn()
        except Exception as e:  # 한 장이 실패해도 나머지는 찍는다
            print("step failed", i, repr(e), flush=True)
        QTimer.singleShot(delay, lambda: run(i + 1))

    QTimer.singleShot(2500, run)
    app.exec()


if __name__ == "__main__":
    main()
