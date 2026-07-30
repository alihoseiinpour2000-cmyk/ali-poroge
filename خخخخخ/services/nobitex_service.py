import requests


class NobitexService:

    def __init__(self):

        self.base_url = "https://apiv2.nobitex.ir"

        self.headers = {
            "Authorization": "Token ",
            "Content-Type": "application/json"
        }

        self.test_mode = False

    # --------------------------
    # Wallet
    # --------------------------

    def wallet(self):

        try:

            r = requests.get(
                self.base_url + "/users/wallets/list",
                headers=self.headers,
                timeout=15
            )

            print("STATUS:", r.status_code)

            return r.json()

        except Exception as e:

            return {
                "status": "error",
                "message": str(e)
            }

    # --------------------------
    # Balance
    # --------------------------

    def get_balance(self, currency):

        wallet = self.wallet()

        if wallet.get("status") != "ok":
            return 0

        for item in wallet["wallets"]:

            if item["currency"].lower() == currency.lower():

                return float(item["balance"])

        return 0

    # --------------------------
    # BUY MARKET
    # --------------------------

    def buy_market(self, symbol, amount):

        try:
            amount = float(amount)

        except (TypeError, ValueError):

            return {
                "status": "error",
                "message": "Invalid amount"
            }

        if amount <= 0:

            return {
                "status": "error",
                "message": "Invalid amount"
            }

        if self.test_mode:

            return {
                "status": "ok",
                "mode": "TEST",
                "order": {
                    "id": "TEST_BUY",
                    "status": "Done"
                }
            }

        payload = {
            "srcCurrency": "rls",
            "dstCurrency": symbol.lower(),
            "amount": str(amount)
        }

        try:

            r = requests.post(
                self.base_url + "/market/orders/add",
                headers=self.headers,
                json=payload,
                timeout=20
            )


            print("BUY STATUS:", r.status_code)
            print("BUY RESPONSE:", r.text)
            print("BUY SUCCESS:", data)



            if r.status_code != 200:

                return {
                    "status": "error",
                    "code": r.status_code,
                    "message": r.text
                }

            try:

                data = r.json()

            except ValueError:

                return {
                    "status": "error",
                    "message": "Invalid JSON Response"
                }

            if data.get("status") != "ok":

                return data

            

            return data


            

        except Exception as e:

            return {
                "status": "error",
                "message": str(e)
            }

    # --------------------------
    # SELL MARKET
    # --------------------------

    def sell_market(self, symbol, amount):


        try:
            amount = float(amount)

        except (TypeError, ValueError):

            return {
                "status": "error",
                "message": "Invalid amount"
            }

        if amount <= 0:

            return {
                "status": "error",
                "message": "Invalid amount"
            }

        if self.test_mode:

            return {
                "status": "ok",
                "mode": "TEST",
                "order": {
                    "id": "TEST_SELL",
                    "status": "Done"
                }
            }

        payload = {
            "srcCurrency": symbol.lower(),
            "dstCurrency": "rls",
            "amount": str(amount)
        }

        try:

            r = requests.post(
                self.base_url + "/market/orders/add",
                headers=self.headers,
                json=payload,
                timeout=20
            )

            print("SELL STATUS:", r.status_code)
            print("SELL RESPONSE:", r.text)


            if r.status_code != 200:

                return {
                    "status": "error",
                    "code": r.status_code,
                    "message": r.text
                }

            try:

                data = r.json()

            except ValueError:

                return {
                    "status": "error",
                    "message": "Invalid JSON Response"
                }

            if data.get("status") != "ok":

                return data

            print("SELL SUCCESS:", data)

            return data
            
           

        except Exception as e:

            return {
                "status": "error",
                "message": str(e)
            }

    # --------------------------
    # ORDER STATUS
    # --------------------------

    def order_status(self, order_id):

        if self.test_mode:

            return {
                "status": "ok",
                "order": {
                    "id": order_id,
                    "status": "Done"
                }
            }

        payload = {
            "id": order_id
        }

        try:

            r = requests.post(
                self.base_url + "/market/orders/status",
                headers=self.headers,
                json=payload,
                timeout=20
            )

            return r.json()

        except Exception as e:

            return {
                "status": "error",
                "message": str(e)
            }

    # --------------------------
    # LIMIT BUY
    # --------------------------

    def buy_limit(self, symbol, price, amount):

        print(f"LIMIT BUY {symbol} {price}")

        return {
            "status": "TEST"
        }

    # --------------------------
    # LIMIT SELL
    # --------------------------

    def sell_limit(self, symbol, price, amount):

        print(f"LIMIT SELL {symbol} {price}")

        return {
            "status": "TEST"
        }

    # --------------------------
    # CANCEL
    # --------------------------

    def cancel_order(self, order_id):

        print("CANCEL:", order_id)

        return True