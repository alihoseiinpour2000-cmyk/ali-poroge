class PositionManager:


    def __init__(self):

        self.position = None
        self.entry_price = 0
        self.amount = 0



    def open_position(self, price, amount):

        self.position = "LONG"
        self.entry_price = price
        self.amount = amount


        print(
            "OPEN POSITION:",
            price
        )



    def close_position(self, price):

        if not self.position:

            return None


        profit_percent = (
            (price - self.entry_price)
            /
            self.entry_price
        ) * 100


        result = {

            "entry": self.entry_price,

            "exit": price,

            "amount": self.amount,

            "profit_percent": round(
                profit_percent,
                2
            )
        }


        self.position = None
        self.entry_price = 0
        self.amount = 0


        print(
            "CLOSE POSITION:",
            result
        )


        return result



    def check_exit(
        self,
        price,
        stop_loss,
        take_profit
    ):


        if not self.position:

            return "NONE"



        change = (
            (price - self.entry_price)
            /
            self.entry_price
        ) * 100



        if change <= -stop_loss:

            return "STOP_LOSS"



        if change >= take_profit:

            return "TAKE_PROFIT"



        return "HOLD"



    def has_position(self):

        return self.position is not None