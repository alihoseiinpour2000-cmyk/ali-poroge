from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem
)

from database import get_trades



class HistoryPage(QWidget):


    def __init__(self):

        super().__init__()

        self.build_ui()



    def build_ui(self):

        layout = QVBoxLayout()


        title = QLabel(
            "📜 Trade History"
        )

        title.setStyleSheet(
            "font-size:24px;font-weight:bold;"
        )


        self.table = QTableWidget()

        self.table.setColumnCount(7)


        self.table.setHorizontalHeaderLabels([
            "ID",
            "Symbol",
            "Side",
            "Price",
            "Amount",
            "Status",
            "Time"
        ])



        self.refresh = QPushButton(
            "🔄 Refresh"
        )


        self.refresh.clicked.connect(
            self.load_data
        )


        layout.addWidget(title)

        layout.addWidget(
            self.table
        )

        layout.addWidget(
            self.refresh
        )


        self.setLayout(
            layout
        )


        self.load_data()



    def load_data(self):

        trades = get_trades()


        self.table.setRowCount(
            len(trades)
        )


        for row, trade in enumerate(trades):


            for col, value in enumerate(trade):

                self.table.setItem(
                    row,
                    col,
                    QTableWidgetItem(
                        str(value)
                    )
                )