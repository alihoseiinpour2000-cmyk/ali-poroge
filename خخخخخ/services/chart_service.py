import ccxt

exchange = ccxt.binance({
    "enableRateLimit": True
})


class ChartService:

    @staticmethod
    def history(symbol):

        pair = f"{symbol}/USDT"

        candles = exchange.fetch_ohlcv(
            pair,
            timeframe="5m",
            limit=100
        )

        prices = []

        for candle in candles:
            prices.append(candle[4])   # Close Price

        return prices