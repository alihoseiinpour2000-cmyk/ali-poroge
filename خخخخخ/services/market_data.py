import requests
import pandas as pd


class MarketData:

    def __init__(self):

        self.base = "https://apiv2.nobitex.ir"

    def ticker(self, symbol="BTCUSDT"):

        market = symbol.replace("USDT", "-rls")

        url = self.base + "/market/stats"

        r = requests.post(
            url,
            json={
                "srcCurrency": market.split("-")[0],
                "dstCurrency": "rls"
            },
            timeout=15
        )

        data = r.json()

        return float(
            data["stats"][market]["latest"]
        )

    def history(self, symbol="BTCUSDT"):

        market = symbol.replace("USDT", "-rls")

        url = self.base + "/market/udf/history"

        params = {

            "symbol": market,

            "resolution": "1",

            "countback": 200

        }

        r = requests.get(
            url,
            params=params,
            timeout=15
        )

        j = r.json()

        return pd.DataFrame({

            "open": j["o"],

            "high": j["h"],

            "low": j["l"],

            "close": j["c"],

            "volume": j["v"]

        })