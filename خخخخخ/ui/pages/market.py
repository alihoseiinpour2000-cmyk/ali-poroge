from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QComboBox
)

from PySide6.QtCore import (
    Qt,
    QTimer
)

from widgets.live_chart import LiveChart
from widgets.trading_panel import TradingPanel
from services.market_data import MarketData


class MarketPage(QWidget):

    def __init__(self):

        super().__init__()

        self.market = MarketData()

        self.current_symbol = "BTCUSDT"

        self.last_prices = {}

        self.coins = {}

        self.build_ui()

        self.timer = QTimer()

        self.timer.timeout.connect(
            self.refresh_market
        )

        self.timer.start(2000)

    def build_ui(self):

        main = QVBoxLayout(self)

        title = QLabel("📈 AI Trade Manager")

        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size:26px;
            font-weight:bold;
        """)

        main.addWidget(title)

        self.symbol_box = QComboBox()

        self.symbol_box.addItems([
            "BTCUSDT",
            "ETHUSDT",
            "BNBUSDT",
            "SOLUSDT",
            "XRPUSDT"
        ])

        self.symbol_box.currentTextChanged.connect(
            self.change_symbol
        )

        main.addWidget(self.symbol_box)

        grid = QGridLayout()

        symbols = [
            "BTCUSDT",
            "ETHUSDT",
            "BNBUSDT",
            "SOLUSDT",
            "XRPUSDT"
        ]

        for row, symbol in enumerate(symbols):

            name = QLabel(symbol)

            name.setStyleSheet("""
                font-size:16px;
                font-weight:bold;
            """)

            price = QLabel("------")

            price.setStyleSheet("""
                font-size:16px;
            """)

            grid.addWidget(name, row, 0)

            grid.addWidget(price, row, 1)

            self.coins[symbol] = price

        main.addLayout(grid)
        center = QHBoxLayout()

        left = QVBoxLayout()

        right = QVBoxLayout()

        self.chart = LiveChart()

        left.addWidget(self.chart)

        self.trade_panel = TradingPanel()

        right.addWidget(self.trade_panel)

        center.addLayout(left, 3)

        center.addLayout(right, 1)

        main.addLayout(center)

        self.status = QLabel("Connected")

        self.status.setStyleSheet("""
            font-size:15px;
            color:#00aa55;
        """)

        main.addWidget(self.status)

    def change_symbol(self, symbol):

        self.current_symbol = symbol

        if hasattr(self.chart, "prices"):
            self.chart.prices.clear()

        if hasattr(self.chart, "curve"):
            self.chart.curve.setData([])

        self.status.setText(
            f"Watching {symbol}"
        )

    def update_price(self, symbol, price):

        if symbol not in self.coins:
            return

        label = self.coins[symbol]

        if symbol in self.last_prices:

            if price > self.last_prices[symbol]:

                label.setStyleSheet("""
                    color:#00ff55;
                    font-size:16px;
                    font-weight:bold;
                """)

            elif price < self.last_prices[symbol]:

                label.setStyleSheet("""
                    color:#ff4444;
                    font-size:16px;
                    font-weight:bold;
                """)

            else:

                label.setStyleSheet("""
                    color:white;
                    font-size:16px;
                    font-weight:bold;
                """)

        else:

            label.setStyleSheet("""
                color:white;
                font-size:16px;
                font-weight:bold;
            """)

        self.last_prices[symbol] = price

        label.setText(
            f"${price:,.2f}"
        )

                # فقط قیمت ارز انتخاب شده را روی نمودار و AI اعمال کن
        if symbol == self.current_symbol:

            # بروزرسانی نمودار
            if hasattr(self.chart, "add_price"):
                self.chart.add_price(price)

            # اجرای AI فقط اگر فعال باشد
            try:

                result = self.trade_panel.engine.process()

            except Exception as e:

                result = "ERROR"

                print("TradingEngine Error:", e)

            # نمایش وضعیت
            self.trade_panel.status.setText(
                f"{symbol} : ${price:,.2f} | {result}"
            )


    def refresh_market(self):

        try:

            price = self.market.ticker(
                self.current_symbol
            )

            if price is None:
                return

            self.update_price(
                self.current_symbol,
                float(price)
            )

            self.status.setText(
                "Connected"
            )

        except Exception as e:

            self.status.setText(
                "Connection Error"
            )

            print("Market Error :", e)


