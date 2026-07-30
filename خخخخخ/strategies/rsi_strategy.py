class RSIStrategy:

    def check(self, rsi):

        if rsi < 30:
            return "BUY"

        if rsi > 70:
            return "SELL"

        return "HOLD"