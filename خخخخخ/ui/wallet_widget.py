from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QSizePolicy
)

from services.nobitex_service import NobitexService


class WalletWidget(QWidget):

    def __init__(self):
        super().__init__()

        self.api = NobitexService()

        self.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )

        layout = QVBoxLayout(self)

        self.title = QLabel("💰 Nobitex Wallet")

        self.title.setStyleSheet("""
            font-size:24px;
            font-weight:bold;
            padding:10px;
        """)

        layout.addWidget(self.title)

        self.table = QTableWidget()

        self.table.setColumnCount(3)

        self.table.setHorizontalHeaderLabels([
            "Currency",
            "Balance",
            "Rial Value"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.table.verticalHeader().setVisible(False)

        self.table.setAlternatingRowColors(True)

        self.table.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )

        self.table.setStyleSheet("""
            QTableWidget{
                font-size:15px;
                gridline-color:#444;
            }

            QHeaderView::section{
                background:#2f3542;
                color:white;
                font-size:15px;
                font-weight:bold;
                padding:8px;
            }
        """)

        layout.addWidget(self.table, 1)

        self.refresh_btn = QPushButton("🔄 Refresh Wallet")

        self.refresh_btn.setMinimumHeight(45)

        self.refresh_btn.clicked.connect(
            self.load_wallet
        )

        layout.addWidget(self.refresh_btn)

        self.load_wallet()


    def load_wallet(self):

        data = self.api.wallet()

        if data.get("status") != "ok":
            return

        wallets = []

        for item in data["wallets"]:

            if float(item["balance"]) <= 0:
                continue

            wallets.append(item)

        self.table.setRowCount(len(wallets))

        for row, item in enumerate(wallets):

            self.table.setItem(
                row,
                0,
                QTableWidgetItem(item["currency"].upper())
            )

            self.table.setItem(
                row,
                1,
                QTableWidgetItem(item["balance"])
            )

            self.table.setItem(
                row,
                2,
                QTableWidgetItem(f"{item['rialBalance']:,}")
            )

        self.table.resizeRowsToContents()