from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QPushButton,
    QTextEdit,
    QFrame,
    QLineEdit,
    QComboBox
)

from services.trading_controller import TraderThread
from services.trading_config import TradingConfig
from services.nobitex_service import NobitexService
from PySide6.QtWidgets import QScrollArea

class TradingPage(QWidget):

    def __init__(self):

        super().__init__()

        self.trader = None
        self.config = TradingConfig()
        self.api = NobitexService()

        self.build_ui()

    def build_ui(self):

        main = QVBoxLayout()

        # ===========================================
        # TITLE
        # ===========================================

        title = QLabel("🤖 AI AUTO TRADING")

        title.setStyleSheet("""

            font-size:30px;
            font-weight:bold;
            color:white;
            padding:12px;

        """)

        main.addWidget(title)

        # ===========================================
        # STATUS
        # ===========================================

        status_frame = QFrame()

        status_frame.setStyleSheet("""
            background:#20242d;
            border-radius:12px;
        """)

        status_layout = QHBoxLayout(status_frame)

        self.status = QLabel("Status : STOPPED")
        self.signal_label = QLabel("Signal : WAIT")
        self.position_label = QLabel("Position : NONE")
        self.price_label = QLabel("📈 Price : ----")

        status_layout.addWidget(self.status)
        status_layout.addWidget(self.signal_label)
        status_layout.addWidget(self.position_label)
        status_layout.addWidget(self.price_label)

        main.addWidget(status_frame)

        # ===========================================
        # SETTINGS
        # ===========================================

        settings = QFrame()

        settings.setStyleSheet("""

            background:#262b35;

            border-radius:12px;

        """)

        grid = QGridLayout(settings)

        self.mode = QComboBox()
        self.mode.addItems(["TEST","REAL"])

        self.amount = QLineEdit("1")

        self.save = QPushButton("💾 Save")
        self.start = QPushButton("🟢 START")
        self.stop = QPushButton("🔴 STOP")

        self.stop.setEnabled(False)

        grid.addWidget(QLabel("Mode"),0,0)
        grid.addWidget(self.mode,0,1)

        grid.addWidget(QLabel("USDT Amount"),1,0)
        grid.addWidget(self.amount,1,1)

        grid.addWidget(self.save,2,0)
        grid.addWidget(self.start,2,1)
        grid.addWidget(self.stop,2,2)

        main.addWidget(settings)

        # ===========================================
        # LOG
        # ===========================================

        log_title = QLabel("Robot Log")

        log_title.setStyleSheet("""

            color:white;

            font-size:18px;

            font-weight:bold;

        """)

        main.addWidget(log_title)

        self.log = QTextEdit()

        self.log.setReadOnly(True)

        self.log.setMinimumHeight(260)

        self.log.setStyleSheet("""

            background:black;

            color:#00ff55;

            font-size:13px;

        """)

        main.addWidget(self.log)

        scroll = QScrollArea()

        scroll.setWidgetResizable(True)


        container = QWidget()

        container.setLayout(main)


        scroll.setWidget(container)


        page_layout = QVBoxLayout()

        page_layout.addWidget(scroll)


        self.setLayout(page_layout)

        
        self.save.clicked.connect(self.save_settings)
        self.start.clicked.connect(self.start_bot)
        self.stop.clicked.connect(self.stop_bot)

        

        # ===========================================
        # LOAD WALLET
        # ===========================================

    def load_wallet(self):

        wallet = self.api.wallet()

        self.wallet.clear()

        if wallet.get("status") != "ok":

            self.wallet.append("Connection Error")

            return

        total = 0

        rial = 0
        usdt = 0

        for item in wallet["wallets"]:

            balance = float(item["balance"])

            if balance <= 0:
                continue

            value = item.get("rialBalance", 0)

            total += value

            if item["currency"].lower() == "rls":
                rial = balance

            if item["currency"].lower() == "usdt":
                usdt = balance

            currency = item["currency"].upper()

            self.wallet.append(
                f"🪙 {currency}"
            )

            self.wallet.append(
                f"Balance : {balance}"
            )

            self.wallet.append(
                f"Value : {value:,.0f} Rial"
            )

            self.wallet.append(
                "────────────────────────────"
            )

        self.rial_label.setText(
            f"💰 Rial : {rial:,.0f}"
        )

        self.usdt_label.setText(
            f"🪙 USDT : {usdt:.6f}"
        )

        self.asset_label.setText(
            f"💵 Assets : {total:,.0f} Rial"
        )

    # ===========================================
    # SAVE SETTINGS
    # ===========================================

    def save_settings(self):

        self.config.save(

            self.mode.currentText(),

            self.amount.text(),

            "2",

            "3"

        )

        self.log.append("Settings Saved.")

    # ===========================================
    # START BOT
    # ===========================================

    def start_bot(self):

        if self.trader is not None:

            self.log.append("Robot already running.")

            return

        self.save_settings()

        self.trader = TraderThread()

        self.trader.log_signal.connect(self.update_log)
        self.trader.price_signal.connect(self.update_price)
        self.trader.signal_signal.connect(self.update_signal)
        self.trader.position_signal.connect(self.update_position)
        self.trader.status_signal.connect(self.update_status)

        self.trader.start()

        self.start.setEnabled(False)
        self.stop.setEnabled(True)

        self.log.append("")
        self.log.append("========== START ==========")
        self.log.append(
            "Mode : " + self.mode.currentText()
        )
        self.log.append(
            "Amount : " + self.amount.text() + " USDT"
        )
        self.log.append("===========================")

    # ===========================================
    # STOP BOT
    # ===========================================

    def stop_bot(self):

        if self.trader is None:
            return

        self.trader.stop()

        self.trader.wait()      # منتظر بمان تا Thread کاملاً متوقف شود

        self.trader = None

        self.start.setEnabled(True)
        self.stop.setEnabled(False)

        self.log.append("")
        self.log.append("========== STOP ==========")
        self.log.append("Robot stopped.")

    # ===========================================
    # UPDATE LOG
    # ===========================================

    def update_log(self, text):

        self.log.append(text)

    # ===========================================
    # UPDATE PRICE
    # ===========================================

    def update_price(self, price):

        if price is None:
            return

        self.price_label.setText(
            f"📈 Price : {price:,.0f} Rial"
        )

    # ===========================================
    # UPDATE SIGNAL
    # ===========================================

    def update_signal(self, signal):

        self.signal_label.setText(
            f"Signal : {signal}"
        )

    # ===========================================
    # UPDATE POSITION
    # ===========================================

    def update_position(self, position):

        self.position_label.setText(
            f"Position : {position}"
        )

    # ===========================================
    # UPDATE STATUS
    # ===========================================

    def update_status(self, status):

        self.status.setText(
            f"Status : {status}"
        )