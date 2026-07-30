import json
import os







class SimpleStrategy:

    def __init__(self):

        self.file = "data/price_history.json"

        self.prices = []

        self.max_history = 50

        self.load_history()


    def ema(self, prices, period):

        if len(prices) < period:
            return None

        multiplier = 2 / (period + 1)

        ema = sum(prices[:period]) / period

        for price in prices[period:]:

            ema = (
                (price - ema) * multiplier
                + ema
            )

        return ema



    def rsi(self, prices, period=14):

        if len(prices) < period + 1:
            return None


        gains = 0
        losses = 0


        for i in range(
            len(prices)-period,
            len(prices)
        ):

            change = (
                prices[i]
                -
                prices[i-1]
            )


            if change > 0:
                gains += change

            else:
                losses += abs(change)



        if losses == 0:
            return 100


        rs = gains / losses

        return 100 - (
            100 / (1 + rs)
        )



    def analyze(self, price):

        self.prices.append(price)
        self.save_history()


        if len(self.prices) > self.max_history:

            self.prices.pop(0)



        ema20 = self.ema(
            self.prices,
            20
        )


        ema50 = self.ema(
            self.prices,
            50
        )


        rsi = self.rsi(
            self.prices
        )


        print(
            "PRICE:",
            price,
            "EMA20:",
            ema20,
            "EMA50:",
            ema50,
            "RSI:",
            rsi
        )



        # اطلاعات کافی نداریم

        if ema20 is None or ema50 is None or rsi is None:

            return "WAIT"



        # روند صعودی + RSI مناسب

        if (
            ema20 > ema50
            and 35 <= rsi <= 60
        ):
            return "BUY"



        # خروج از خرید

        if (
            ema20 < ema50
            or rsi >= 70
        ):
            return "SELL"


        print(
            "HISTORY:",
            len(self.prices),
            "/ &"
        )


        return "WAIT"


    def load_history(self):

        try:

            if os.path.exists(self.file):

                with open(
                    self.file,
                    "r"
                ) as f:

                    self.prices = json.load(f)

        except:

            self.prices = []



    def save_history(self):

        try:

            os.makedirs(
                "data",
                exist_ok=True
            )

            with open(
                self.file,
                "w"
            ) as f:

                json.dump(
                    self.prices,
                    f
                )

        except Exception as e:

            print(
                "SAVE HISTORY ERROR:",
                e
            )