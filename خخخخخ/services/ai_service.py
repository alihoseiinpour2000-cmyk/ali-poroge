import pandas as pd
import ta


class AIService:

    @staticmethod
    def analyze(prices):

        df = pd.DataFrame()

        df["close"] = prices

        # RSI
        df["rsi"] = ta.momentum.RSIIndicator(
            df["close"],
            window=14
        ).rsi()

        # EMA20
        df["ema20"] = ta.trend.EMAIndicator(
            df["close"],
            window=20
        ).ema_indicator()

        last_price = df["close"].iloc[-1]
        last_rsi = df["rsi"].iloc[-1]
        last_ema = df["ema20"].iloc[-1]

        signal = "HOLD"

        if last_price > last_ema and last_rsi < 70:
            signal = "BUY"

        elif last_price < last_ema and last_rsi > 30:
            signal = "SELL"

        return {
            "price": round(last_price, 2),
            "rsi": round(last_rsi, 2),
            "ema": round(last_ema, 2),
            "signal": signal
        }