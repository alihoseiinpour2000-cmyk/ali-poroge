import time

from services.nobitex_service import NobitexService
from services.market_service import MarketService
from strategies.simple_strategy import SimpleStrategy
from services.position_manager import PositionManager
from services.trading_config import TradingConfig
from services.trade_service import TradeService



class AutoTrader:


    def __init__(self):

        self.nobitex = NobitexService()

        self.market = MarketService()

        self.strategy = SimpleStrategy()

        self.position = PositionManager()

        self.config = TradingConfig()

        self.trade_db = TradeService()
        self.log_callback = None
        self.price_callback = None
        self.signal_callback = None
        self.position_callback = None
        self.status_callback = None
        self.nobitex.test_mode = (
            self.config.mode() == "TEST"
        )
        
        self.running = False

        self.waiting_order = False
        self.entry_price = None
        self.entry_amount = 0

        self.last_trade_time = 0
        self.entry_price = None


    def start(self):
        if self.status_callback:
             self.status_callback("RUNNING")
        self.running = True

        print(
            "AUTO TRADER STARTED"
        )


        while self.running:

            try:

                price = self.market.ticker(
                    "USDT"
                )
                if self.price_callback:
                    self.price_callback(price)
                if self.log_callback:
                    self.log_callback(f"PRICE : {price}")


                if price is None:

                    time.sleep(5)

                    continue



                position_status = self.position.check_exit(
                    price,
                    self.config.stop_loss(),
                    self.config.take_profit()
                )
                if self.position_callback:
                    if self.position.has_position():
                        self.position_callback("OPEN")
                    else:
                        self.position_callback("NONE")


                print(
                    "POSITION:",
                    position_status
                )



                signal = self.strategy.analyze(
                    price
                )
                if self.signal_callback:
                    self.signal_callback(signal)
                if self.log_callback:
                    self.log_callback(f"SIGNAL : {signal}")


                print(
                    "PRICE:",
                    price,
                    "SIGNAL:",
                    signal
                )



                amount = self.config.amount()



                # =========================
                # STOP LOSS
                # =========================

                if position_status == "STOP_LOSS":


                    print(
                        "STOP LOSS TRIGGERED"
                    )


                    result = self.nobitex.sell_market(
                        "USDT",
                        amount
                    )

                    order = result.get("order", {})
                    order_id = order.get("id")

                    self.trade_db.add_trade(
                        order_id,
                        "USDT",
                        "SELL",
                        price,
                        amount,
                        "STOP_LOSS"
                    )


                    self.position.close_position(
                        price
                    )


                    print(result)
                    if self.log_callback:
                        self.log_callback(f"ORDER ID : {order_id}")

                    time.sleep(
                        self.config.interval()
                    )

                    continue



                # =========================
                # TAKE PROFIT
                # =========================

                if position_status == "TAKE_PROFIT":


                    print(
                        "TAKE PROFIT TRIGGERED"
                    )


                    result = self.nobitex.sell_market(
                        "USDT",
                        amount
                    )

                    order = result.get("order", {})
                    order_id = order.get("id")

                    self.trade_db.add_trade(
                        order_id,
                        "USDT",
                        "SELL",
                        price,
                        amount,
                        "TAKE_PROFIT"
                    )


                    self.position.close_position(
                        price
                    )


                    print(result)

                    if self.log_callback:
                        self.log_callback(f"ORDER ID : {order_id}")


                    time.sleep(
                        self.config.interval()
                    )

                    continue




                # =========================
                # BUY
                # =========================

                if amount > 1:

                    amount = 1
                
                
                if signal == "BUY" and not self.position.has_position():

                    if self.waiting_order:
                        continue


                    # حداقل دو دقیقه بین معاملات
                    if time.time() - self.last_trade_time < 120:

                        if self.log_callback:
                            self.log_callback("Waiting cooldown...")

                        continue            

                    self.waiting_order = True

                    balance = self.nobitex.get_balance("rls")

                    print("RIAL BALANCE:", balance)

                    need_money = price * amount

                    if balance < need_money:

                        self.waiting_order = False

                        if self.log_callback:
                            self.log_callback("Not enough Rial")

                        continue

                    if amount <= 0:

                        self.waiting_order = False

                        if self.log_callback:
                            self.log_callback("Invalid amount")
                            
                        continue            

                    result = self.nobitex.buy_market(
                        "USDT",
                        amount
                    )

                    print(result)

                   

                    if result and result.get("status") == "ok":

                
                        order = result.get("order", {})
                        order_id = order.get("id")

                        print("ORDER :", order)
                        
                        if self.log_callback:
                            self.log_callback(str(order))


                        self.trade_db.add_trade(
                            order_id,
                            "USDT",
                            "BUY",
                            price,
                            amount,
                            "OPEN"
                        )
                        self.entry_price = price
                        self.entry_amount = amount

                        self.position.open_position(
                            price,
                            amount
                        )

                      

                        self.last_trade_time = time.time()

                        print(f"OPEN POSITION: {price}")

                        if self.log_callback:
                            self.log_callback(f"OPEN POSITION : {price}")

                        if self.position_callback:
                            self.position_callback("OPEN")

                        if self.log_callback:
                            self.log_callback(f"BUY @ {price}")
                            self.log_callback(f"ORDER ID : {order_id}")

                    else:

                        print("BUY ERROR:", result)

                        if self.log_callback:
                            self.log_callback("BUY FAILED")
                            self.log_callback(str(result))

                    self.waiting_order = False




                # =========================
                # SELL
                # =========================

                elif signal == "SELL":

                    # اگر هیچ پوزیشن بازی نداریم چیزی برای فروش نیست
                    if not self.position.has_position():
                        continue

                    if self.waiting_order:
                        continue

                    # حداقل دو دقیقه بین معاملات
                    if time.time() - self.last_trade_time < 120:

                        if self.log_callback:
                            self.log_callback("Waiting cooldown...")

                        continue

                    self.waiting_order = True

                    if self.waiting_order:
                        continue

                    self.waiting_order = True

                    usdt = self.nobitex.get_balance("usdt")

                    if amount <= 0:

                        self.waiting_order = False

                        if self.log_callback:
                            self.log_callback("Invalid amount")

                        continue

                    print("USDT BALANCE:", usdt)

                    if usdt < amount:

                        self.waiting_order = False

                        if self.log_callback:
                            self.log_callback("Not enough USDT")

                        continue

                    result = self.nobitex.sell_market(
                        "USDT",
                        amount
                    )

                    print(result)

                    if result and result.get("status") == "ok":

                        order = result.get("order", {})
                        order_id = order.get("id")

                        self.trade_db.add_trade(
                            order_id,
                            "USDT",
                            "SELL",
                            price,
                            amount,
                            "CLOSED"
                        )

                        self.position.close_position(price)

                        self.last_trade_time = time.time()

                        profit = 0

                        if self.entry_price is not None:
                            profit = (price - self.entry_price) * self.entry_amount

                        print(f"PROFIT : {profit:,.0f} Rial")

                        if self.log_callback:
                            self.log_callback(f"Profit : {profit:,.0f} Rial")

                        self.entry_price = None
                        self.entry_amount = 0

                        print(f"CLOSE POSITION: {price}")

                        if self.log_callback:
                            self.log_callback(f"CLOSE POSITION : {price}")

                        if self.position_callback:
                            self.position_callback("NONE")

                        if self.log_callback:
                            self.log_callback(f"SELL @ {price}")
                            self.log_callback(f"ORDER ID : {order_id}")

                    else:

                        print("SELL ERROR:", result)

                        if self.log_callback:
                            self.log_callback("SELL FAILED")
                            self.log_callback(str(result))

                    self.waiting_order = False



                time.sleep(
                    self.config.interval()
                )

            except Exception as e:

                print("AUTO TRADER ERROR:", e)
                self.waiting_order = False

                if self.log_callback:
                    self.log_callback(f"ERROR : {e}")

                time.sleep(5)



    def stop(self):

        self.running = False

        self.waiting_order = False

        print(
            "AUTO TRADER STOPPED"
        )

        if self.status_callback:
            self.status_callback("STOPPED")

        if self.log_callback:
            self.log_callback("Robot stopped.")