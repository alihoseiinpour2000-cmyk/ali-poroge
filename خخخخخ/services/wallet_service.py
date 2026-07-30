from services.nobitex_service import NobitexService


class WalletService:

    def __init__(self):
        self.api = NobitexService()


    def get_wallets(self):

        result = self.api.wallet()

        if result.get("status") != "ok":
            return []

        wallets = []

        for item in result["wallets"]:

            if float(item["balance"]) > 0:

                wallets.append({
                    "currency": item["currency"].upper(),
                    "balance": item["balance"],
                    "rial": item["rialBalance"]
                })

        return wallets