from binance.client import Client
import json


class TradingService:

    def __init__(self):

        with open("config.json", "r") as f:
            cfg = json.load(f)

        self.client = Client(
            cfg["api_key"],
            cfg["secret_key"]
        )

    def buy_market(self, symbol, usdt_amount):

        price = float(
            self.client.get_symbol_ticker(
                symbol=symbol
            )["price"]
        )

        qty = round(usdt_amount / price, 5)

        return self.client.order_market_buy(
            symbol=symbol,
            quantity=qty
        )

    def sell_market(self, symbol, qty):

        return self.client.order_market_sell(
            symbol=symbol,
            quantity=qty
        )
    