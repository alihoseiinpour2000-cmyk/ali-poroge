from services.nobitex_service import NobitexService
from services.ai_engine import AIEngine
from services.market_data import MarketData
from risk.risk_manager import RiskManager
from indicators.rsi import calculate_rsi
from indicators.ema import ema
from indicators.indicator_engine import IndicatorEngine
from database import add_trade


class TradingEngine:

    def __init__(self):

        self.exchange = NobitexService()
        self.market = MarketData()
        self.ai = AIEngine()
        self.risk = RiskManager()

        self.symbol = "BTCUSDT"

        self.auto_trade = False
        self.indicators = IndicatorEngine()
    def enable(self):

        self.auto_trade = True

    def disable(self):

        self.auto_trade = False

    def process(self, indicators=None):

        if not self.auto_trade:
            return "AUTO OFF"

        indicators = self.get_indicators()

        print(indicators)

        decision = self.ai.analyze(indicators)

        print("AI Decision :", decision)

        if decision == "BUY":
            return self.buy()

        elif decision == "SELL":
            return self.sell()

        return "HOLD"

    def get_indicators(self):

        candles = self.market.history(
            self.symbol
        )

        if candles.empty:

            return {

                "price": 0,

                "rsi": 50,

                "ema20": 0,

                "ema50": 0

            }

        return self.indicators.calculate(
            candles
        )

    def buy(self):

        balance = 1000000

        amount = self.risk.calculate_position(
            balance
        )

        result = self.exchange.buy_market(
            self.symbol,
            amount
        )

        print(result)
        add_trade(

            self.symbol,

            "BUY",

            0,

            amount,

            "SUCCESS"

        )

        return "BUY"

    def sell(self):

        balance = 1000000

        amount = self.risk.calculate_position(
            balance
        )

        result = self.exchange.sell_market(
            self.symbol,
            amount
        )

        print(result)
        add_trade(

            self.symbol,

            "SELL",

            0,

            amount,

            "SUCCESS"

        )

        return "SELL"