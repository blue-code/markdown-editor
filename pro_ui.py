"""Pro 라이선스의 Qt 쪽 — 워커 쓰레드 브리지와 짧은 업그레이드 화면.

원칙: 시작할 때나 일하는 중에 먼저 띄우지 않는다. 잠긴 기능을 눌렀을 때, 또는 도움말 메뉴에서
직접 열었을 때만 보인다. 한 화면 안에서 무엇이 풀리고 무엇이 무료로 남는지와 가격을 보여 주고 끝낸다.
"""

import queue
import threading

from PyQt6.QtCore import QObject, Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QDialog, QHBoxLayout, QLabel, QPushButton, QVBoxLayout,
)

from i18n import tr
from licensing import PurchaseResult, StoreUnavailable
from pro_features import FREE_HIGHLIGHTS, PRO_FEATURES


class LicenseController(QObject):
    """ProLicenseService 를 단일 워커 쓰레드에서 돌리고 결과를 시그널로 돌려준다.

    시그널은 반드시 QObject 의 메서드에 연결할 것 — 람다에 연결하면 워커 쓰레드에서 실행된다.
    워커를 하나로 둔 이유: StoreContext 호출이 겹치면(조회 중 구매) 결과 순서가 꼬일 수 있다.
    워커는 데몬 쓰레드다 — ThreadPoolExecutor 쓰레드는 인터프리터 종료 때 join 되어,
    스토어 조회 중에 창을 닫으면 프로세스가 최대 15초 남아 있었다 (Codex 리뷰 지적).

    구매는 세 단계: 워커에서 상품 조회 → UI 쓰레드에서 결제 시작(RequestPurchaseAsync 계약)
    → 완료 콜백을 시그널로 받아 워커에서 판정 반영.
    """

    entitlement_changed = pyqtSignal(object)
    purchase_finished = pyqtSignal(object)
    restore_finished = pyqtSignal(object)
    price_ready = pyqtSignal(object)
    # 내부용: 워커/WinRT 쓰레드 → UI 쓰레드
    _product_found = pyqtSignal(object)
    _store_result = pyqtSignal(object)

    def __init__(self, service, parent=None):
        super().__init__(parent)
        self.service = service
        self._price = None
        self._jobs = queue.Queue()
        self._closed = False
        self._worker = threading.Thread(target=self._run_jobs, name="nebula-store", daemon=True)
        self._worker.start()
        self._product_found.connect(self._on_product_found)
        self._store_result.connect(self._on_store_result)

    def _run_jobs(self):
        while True:
            job = self._jobs.get()
            if job is None:
                return
            try:
                job()
            except Exception:
                # 워커가 죽으면 이후 조회·구매가 전부 멈춘다 — 한 작업의 실패는 삼킨다
                pass

    @property
    def entitlement(self):
        return self.service.current

    @property
    def is_pro(self):
        return self.service.current.is_pro

    @property
    def price(self):
        return self._price

    def _submit(self, fn):
        if not self._closed:
            self._jobs.put(fn)

    @staticmethod
    def _changed(before, after):
        # 캐시에서 읽었는지(from_cache)는 비교하지 않는다 — 그걸 넣으면 Pro 사용자가 매번 '변경'으로 잡힌다
        return (before.is_pro, before.source) != (after.is_pro, after.source)

    def refresh_async(self):
        def job():
            before = self.service.current
            after = self.service.refresh()
            if self._changed(before, after):
                self.entitlement_changed.emit(after)
        self._submit(job)

    def price_async(self):
        def job():
            self._price = self.service.price()
            self.price_ready.emit(self._price)
        self._submit(job)

    def purchase_async(self):
        def find():
            try:
                product = self.service.gateway.find_pro_product()
            except StoreUnavailable:
                product = PurchaseResult.FAILED
            self._product_found.emit(PurchaseResult.UNAVAILABLE if product is None else product)
        self._submit(find)

    def _on_product_found(self, product):
        # UI 쓰레드 — 여기서 결제 창을 연다
        if isinstance(product, PurchaseResult):
            self._finish_purchase(product)
            return
        try:
            self.service.gateway.begin_purchase(product, self._store_result.emit)
        except Exception:
            self._finish_purchase(PurchaseResult.FAILED)

    def _on_store_result(self, result):
        self._finish_purchase(result)

    def _finish_purchase(self, result):
        def job():
            before = self.service.current
            final = self.service.finish_purchase(result)
            self.purchase_finished.emit(final)
            if self._changed(before, self.service.current):
                self.entitlement_changed.emit(self.service.current)
        self._submit(job)

    def restore_async(self):
        def job():
            before = self.service.current
            after = self.service.restore()
            self.restore_finished.emit(after)
            if self._changed(before, after):
                self.entitlement_changed.emit(after)
        self._submit(job)

    def shutdown(self):
        # 기다리지 않는다 — 데몬 쓰레드라 진행 중인 스토어 호출이 있어도 프로세스 종료를 막지 않는다
        self._closed = True
        self._jobs.put(None)


def source_text(entitlement):
    if not entitlement.is_pro:
        return tr("무료")
    if entitlement.source == "developer":
        return tr("Pro (개발 실행)")
    return tr("Pro (평생 이용권)")


class ProUpgradeDialog(QDialog):
    """잠긴 기능을 눌렀을 때 뜨는 업그레이드 화면. 구매/복원에 성공하면 accept 로 닫힌다."""

    def __init__(self, controller, feature=None, parent=None):
        super().__init__(parent)
        self.controller = controller
        self._busy = False
        self.setWindowTitle("Nebula Note Pro")
        self.setMinimumWidth(420)
        self._build(feature)
        controller.purchase_finished.connect(self._on_purchase_finished)
        controller.restore_finished.connect(self._on_restore_finished)
        controller.price_ready.connect(self._on_price)
        if controller.price:
            self._on_price(controller.price)
        elif not controller.is_pro:
            controller.price_async()

    def _build(self, feature):
        layout = QVBoxLayout(self)
        layout.setSpacing(10)

        if self.controller.is_pro:
            title = tr("Pro 가 활성화되어 있습니다")
        elif feature in PRO_FEATURES:
            title = tr("{feature} — Pro 기능입니다", feature=tr(PRO_FEATURES[feature]))
        else:
            title = tr("Nebula Note Pro 로 업그레이드")
        heading = QLabel(f"<h3 style='margin:0'>{title}</h3>")
        heading.setWordWrap(True)
        layout.addWidget(heading)

        subtitle = QLabel(tr("한 번 구매하면 평생 사용 · 구독 없음 · 같은 Microsoft 계정의 PC 에서 사용"))
        subtitle.setWordWrap(True)
        layout.addWidget(subtitle)

        items = "".join(f"<li>{tr(label)}</li>" for label in PRO_FEATURES.values())
        pro_list = QLabel(f"<b>{tr('Pro 에서 풀리는 기능')}</b><ul style='margin-top:4px'>{items}</ul>")
        pro_list.setWordWrap(True)
        layout.addWidget(pro_list)

        free = ", ".join(tr(item) for item in FREE_HIGHLIGHTS)
        free_label = QLabel(tr("무료로 계속 사용: {items}", items=free))
        free_label.setWordWrap(True)
        free_label.setStyleSheet("color: gray;")
        layout.addWidget(free_label)

        self.status_label = QLabel("")
        self.status_label.setWordWrap(True)
        layout.addWidget(self.status_label)

        buttons = QHBoxLayout()
        self.restore_btn = QPushButton(tr("구매 복원"))
        self.restore_btn.clicked.connect(self.start_restore)
        self.later_btn = QPushButton(tr("닫기") if self.controller.is_pro else tr("나중에"))
        self.later_btn.clicked.connect(self.reject)
        self.buy_btn = QPushButton(tr("Pro 잠금 해제"))
        self.buy_btn.setDefault(True)
        self.buy_btn.clicked.connect(self._buy)
        buttons.addWidget(self.restore_btn)
        buttons.addStretch()
        buttons.addWidget(self.later_btn)
        buttons.addWidget(self.buy_btn)
        layout.addLayout(buttons)

        if self.controller.is_pro:
            self.buy_btn.hide()
            self.restore_btn.hide()
            self.status_label.setText(tr("라이선스: {status}", status=source_text(self.controller.entitlement)))
        else:
            self.status_label.setText(tr("가격 확인 중…"))

    def _set_busy(self, busy, message=""):
        self._busy = busy
        for btn in (self.buy_btn, self.restore_btn, self.later_btn):
            btn.setEnabled(not busy)
        self.status_label.setText(message)

    def _buy(self):
        self._set_busy(True, tr("Microsoft Store 결제 창을 여는 중…"))
        self.controller.purchase_async()

    def start_restore(self):
        self._set_busy(True, tr("구매 내역을 확인하는 중…"))
        self.controller.restore_async()

    def _on_price(self, price):
        if self._busy or self.controller.is_pro:
            return
        if price:
            self.buy_btn.setText(tr("Pro 잠금 해제 · {price}", price=price))
            # 가격은 화면이 뜬 뒤에 도착한다 — 앱 스타일시트의 패딩 때문에 버튼이 늘어나지 않아 글자가 잘렸다
            self.buy_btn.setMinimumWidth(self.buy_btn.sizeHint().width() + 16)
            self.adjustSize()
            self.status_label.setText("")
        else:
            self.status_label.setText(tr("일회성 구매"))

    def _on_purchase_finished(self, result):
        if not self._busy:
            return
        if result.unlocks:
            self._busy = False
            self.accept()
            return
        messages = {
            PurchaseResult.CANCELLED: "",
            PurchaseResult.UNAVAILABLE: tr("지금은 Pro 를 구매할 수 없습니다. 인터넷 연결을 확인하고 잠시 후 다시 시도하세요."),
        }
        self._set_busy(False, messages.get(result, tr("구매를 완료하지 못했습니다. 잠시 후 다시 시도하세요.")))

    def _on_restore_finished(self, entitlement):
        if not self._busy:
            return
        if entitlement.is_pro:
            self._busy = False
            self.accept()
            return
        self._set_busy(False, tr("이 Microsoft 계정에서 Pro 구매 내역을 찾지 못했습니다."))

    def reject(self):
        # 결제 창이 떠 있는 동안 닫으면 결과를 받을 곳이 없어진다
        if self._busy:
            return
        super().reject()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape and self._busy:
            return
        super().keyPressEvent(event)
