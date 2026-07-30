from database import add_trade, get_trades


class TradeService:

    def add_trade(
        self,
        order_id,
        symbol,
        side,
        price,
        amount,
        status
    ):

        add_trade(
            order_id,
            symbol,
            side,
            price,
            amount,
            status
        )

    def history(self):

        return get_trades()