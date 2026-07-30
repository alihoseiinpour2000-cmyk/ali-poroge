from ui.pages.users import UsersPage
from ui.pages.market import MarketPage
from ui.pages.history import HistoryPage
from ui.pages.trading import TradingPage
from ui.wallet_widget import WalletWidget

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QListWidget,
    QLabel,
    QStackedWidget,
    QFrame,
    QSizePolicy
)

from PySide6.QtCore import Qt


class Dashboard(QWidget):

    def __init__(self, role):
        super().__init__()

        self.role = role

        self.setWindowTitle("AI Trade Manager")

        self.resize(1600, 900)

        self.setStyleSheet("""

        QWidget{
            background:#20232A;
            color:white;
            font-size:14px;
        }

        QListWidget{
            background:#2C313C;
            border:none;
            color:white;
            font-size:15px;
        }

        QListWidget::item{
            padding:14px;
        }

        QListWidget::item:selected{
            background:#0078D7;
            border-radius:6px;
        }

        QLabel{
            color:white;
        }

        """)

        self.build_ui()


    def build_ui(self):

        layout = QHBoxLayout(self)

        layout.setContentsMargins(0,0,0,0)

        # ===========================
        # LEFT MENU
        # ===========================

        self.menu = QListWidget()

        self.menu.setFixedWidth(230)

        self.menu.addItems([

            "🏠 Dashboard",
            "👥 Users",
            "📈 Market",
            "🤖 Trading",
            "📜 History",
            "🤖 AI Assistant",
            "📡 Signals",
            "⚙ Settings"

        ])

        layout.addWidget(self.menu)

        # ===========================
        # STACK
        # ===========================

        self.pages = QStackedWidget()

        layout.addWidget(self.pages)

        # ===========================
        # DASHBOARD PAGE
        # ===========================

        dashboard_page = QWidget()

        dashboard_layout = QVBoxLayout(dashboard_page)

        dashboard_layout.setContentsMargins(20,20,20,20)

        dashboard_layout.setSpacing(20)

        title = QLabel("AI Trade Manager")

        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""

            font-size:34px;
            font-weight:bold;

        """)

        dashboard_layout.addWidget(title)

        welcome = QLabel(f"Welcome : {self.role}")

        welcome.setAlignment(Qt.AlignCenter)

        welcome.setStyleSheet("""

            color:#bbbbbb;
            font-size:18px;

        """)

        dashboard_layout.addWidget(welcome)

        self.wallet = WalletWidget()

        self.wallet.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Expanding

        )

        dashboard_layout.addWidget(

            self.wallet,

            1

        )


        # ===========================
        # OTHER PAGES
        # ===========================

        self.users_page = UsersPage()

        self.market_page = MarketPage()

        self.trading_page = TradingPage()

        self.history_page = HistoryPage()

        # -----------------------------
        # AI Assistant
        # -----------------------------

        ai_page = QWidget()

        ai_layout = QVBoxLayout(ai_page)

        ai_title = QLabel("🤖 AI Assistant")

        ai_title.setAlignment(Qt.AlignCenter)

        ai_title.setStyleSheet("""
            font-size:30px;
            font-weight:bold;
        """)

        ai_text = QLabel("Coming Soon")

        ai_text.setAlignment(Qt.AlignCenter)

        ai_text.setStyleSheet("""
            color:#AAAAAA;
            font-size:18px;
        """)

        ai_layout.addStretch()

        ai_layout.addWidget(ai_title)

        ai_layout.addWidget(ai_text)

        ai_layout.addStretch()

        # -----------------------------
        # Signals
        # -----------------------------

        signals_page = QWidget()

        signals_layout = QVBoxLayout(signals_page)

        signals_title = QLabel("📡 Trading Signals")

        signals_title.setAlignment(Qt.AlignCenter)

        signals_title.setStyleSheet("""
            font-size:30px;
            font-weight:bold;
        """)

        signals_text = QLabel("Coming Soon")

        signals_text.setAlignment(Qt.AlignCenter)

        signals_text.setStyleSheet("""
            color:#AAAAAA;
            font-size:18px;
        """)

        signals_layout.addStretch()

        signals_layout.addWidget(signals_title)

        signals_layout.addWidget(signals_text)

        signals_layout.addStretch()

        # -----------------------------
        # Settings
        # -----------------------------

        settings_page = QWidget()

        settings_layout = QVBoxLayout(settings_page)

        settings_title = QLabel("⚙ Settings")

        settings_title.setAlignment(Qt.AlignCenter)

        settings_title.setStyleSheet("""
            font-size:30px;
            font-weight:bold;
        """)

        settings_text = QLabel("Coming Soon")

        settings_text.setAlignment(Qt.AlignCenter)

        settings_text.setStyleSheet("""
            color:#AAAAAA;
            font-size:18px;
        """)

        settings_layout.addStretch()

        settings_layout.addWidget(settings_title)

        settings_layout.addWidget(settings_text)

        settings_layout.addStretch()

        # ===========================
        # ADD PAGES
        # ===========================

        self.pages.addWidget(dashboard_page)

        self.pages.addWidget(self.users_page)

        self.pages.addWidget(self.market_page)

        self.pages.addWidget(self.trading_page)

        self.pages.addWidget(self.history_page)

        self.pages.addWidget(ai_page)

        self.pages.addWidget(signals_page)

        self.pages.addWidget(settings_page)

        self.menu.currentRowChanged.connect(
            self.change_page
        )

        self.menu.setCurrentRow(0)

    # ===========================
    # CHANGE PAGE
    # ===========================

    def change_page(self, index):

        self.pages.setCurrentIndex(index)