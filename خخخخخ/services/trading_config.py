import json


class TradingConfig:

    def __init__(self):

        self.file = "config.json"

        with open(
            self.file,
            "r",
            encoding="utf-8"
        ) as f:

            self.data = json.load(f)

        self.settings = self.data.get(
            "trading",
            {}
        )

    # ------------------------
    # Save
    # ------------------------

    def save(
        self,
        mode,
        amount,
        stop_loss,
        take_profit
    ):

        self.data["trading"] = {

            "mode": mode,

            "amount": float(amount),

            "stop_loss": float(stop_loss),

            "take_profit": float(take_profit),

            "interval": self.interval()

        }

        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.data,
                f,
                indent=4,
                ensure_ascii=False
            )

        self.settings = self.data["trading"]

    # ------------------------

    def amount(self):

        return self.settings.get(
            "amount",
            0.1
        )

    def stop_loss(self):

        return self.settings.get(
            "stop_loss",
            2
        )

    def take_profit(self):

        return self.settings.get(
            "take_profit",
            3
        )

    def mode(self):

        return self.settings.get(
            "mode",
            "TEST"
        )

    def interval(self):

        return self.settings.get(
            "interval",
            30
        )