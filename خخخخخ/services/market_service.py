import requests


class MarketService:


    def __init__(self):

        self.base_url = (
            "https://apiv2.nobitex.ir"
        )


    def usdt_price(self):

        url = (
            self.base_url +
            "/market/udf/instruments"
        )


        try:

            r = requests.get(
                url,
                timeout=10
            )

            data = r.json()

            return data


        except Exception as e:

            return {
                "error": str(e)
            }


    def ticker(self, symbol="USDT"):

        url = self.base_url + "/market/stats"

        params = {
            "srcCurrency": "usdt",
            "dstCurrency": "rls"
        }

        try:

            r = requests.get(
                url,
                params=params,
                timeout=10
            )

            if r.status_code != 200:
                print("Market Status:", r.status_code)
                return None

            data = r.json()

            stats = data.get("stats", {})

            pair = stats.get("usdt-rls")

            if pair is None:
                return None

            return float(pair["latest"])

        except Exception as e:

            print("Market Error:", e)

            return None