from PySide6.QtCore import QThread, Signal

from services.auto_trader import AutoTrader


class TraderThread(QThread):

    log_signal = Signal(str)

    price_signal = Signal(float)

    signal_signal = Signal(str)

    position_signal = Signal(str)

    status_signal = Signal(str)


    def __init__(self):

        super().__init__()

        self.trader = AutoTrader()

        self.trader.log_callback = self.send_log
        self.trader.price_callback = self.send_price
        self.trader.signal_callback = self.send_signal
        self.trader.position_callback = self.send_position
        self.trader.status_callback = self.send_status


    def run(self):

        self.trader.start()


    def stop(self):

        self.trader.stop()


    def send_log(self, text):

        self.log_signal.emit(str(text))


    def send_price(self, price):

        self.price_signal.emit(float(price))


    def send_signal(self, signal):

        self.signal_signal.emit(signal)


    def send_position(self, position):

        self.position_signal.emit(position)


    def send_status(self, status):

        self.status_signal.emit(status)