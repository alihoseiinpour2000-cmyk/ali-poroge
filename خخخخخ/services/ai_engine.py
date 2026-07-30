class AIEngine:

    def analyze(self, data):

        score = 0

        if data["rsi"] < 30:

            score += 30

        elif data["rsi"] > 70:

            score -= 30

        if data["ema20"] > data["ema50"]:

            score += 25

        else:

            score -= 25

        if score >= 30:

            return "BUY"

        if score <= -30:

            return "SELL"

        return "HOLD"