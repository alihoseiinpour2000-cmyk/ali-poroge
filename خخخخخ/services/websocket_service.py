# import json
# import threading
# import websocket


# class BinanceSocket:

#     def __init__(self, symbol, callback):

#         self.symbol = symbol.lower() + "usdt"
#         self.callback = callback

#     def on_message(self, ws, message):

#         data = json.loads(message)

#         if "c" in data:
#             self.callback(float(data["c"]))

#     def on_error(self, ws, error):
#         print(f"{self.symbol} Socket Error:", error)

#     def on_close(self, ws, code, msg):
#         print(f"{self.symbol} Socket Closed")

#     def on_open(self, ws):
#         print(f"{self.symbol} Connected")

#     def start(self):

#         url = f"wss://stream.binance.com:9443/ws/{self.symbol}@ticker"

#         ws = websocket.WebSocketApp(
#             url,
#             on_open=self.on_open,
#             on_message=self.on_message,
#             on_error=self.on_error,
#             on_close=self.on_close
#         )

#         threading.Thread(
#             target=ws.run_forever,
#             daemon=True
#         ).start()

# class BinanceDepthSocket:

#     def __init__(self, symbol, callback):

#         self.symbol = symbol.lower() + "usdt"
#         self.callback = callback

#     def on_message(self, ws, message):

#         data = json.loads(message)

#         self.callback(data)

#     def on_error(self, ws, error):

#         print(error)

#     def on_close(self, ws, code, msg):

#         print("Depth Closed")

#     def start(self):

#         url = f"wss://stream.binance.com:9443/ws/{self.symbol}@depth10"

#         ws = websocket.WebSocketApp(
#             url,
#             on_message=self.on_message,
#             on_error=self.on_error,
#             on_close=self.on_close
#         )

#         threading.Thread(
#             target=ws.run_forever,
#             daemon=True
#         ).start()