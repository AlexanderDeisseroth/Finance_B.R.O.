import asyncio
import websockets
import json
from datetime import datetime

URI = "wss://stream.data.alpaca.markets/v2/iex" # Example public WebSocket URI
# The subscription message specifies what data to receive

#ALPACA TIMEZONE IS 8 HOURS AHEAD

AUTH_MESSAGE = json.dumps({
    "action": "auth",
    "key": "PKED2N5P6KFDMPZN2NEY5DE7MN",
    "secret": "3WSTkx2TS9SaCTqr6ohBeYQdaLFgsFMCrCowkufRAN5C"
})





tickers = ['BX', 'IGV', 'SPY', 'WMT', 'PYPL', 'AMD', 'AXP', 'FRSH', 'GLW', 'XLU', 'DKNG', 'QQQ', 'DOW', 'XYZ', 'AMZN', 'SCHW', 'XOM', 'UNH', 'FLG', 'SOXL', 'TFC', 'IVZ', 'HL', 'IWM', 'CPNG', 'FITB', 'O', 'RUN', 'CIFR', 'PSKY', 'APLD', 'ASTS', 'XLK', 'CFG', 'WFC', 'MSFT', 'USB', 'NCLH', 'NOW', 'AVGO', 'SO', 'BYND', 'TQQQ', 'BAC', 'AG', 'COMP', 'IAG', 'VG', 'CRM', 'NEE', 'XLF', 'KO', 'TTD', 'GOOGL', 'WBD', 'XLE', 'AAPL', 'TSLA', 'FIGS', 'RSP', 'IREN', 'CMCSA', 'TSLL', 'KRE', 'XLI', 'NFLX', 'JAAA', 'INTC', 'RKT', 'SLV', 'HPE', 'SQQQ', 'FCX', 'VZ', 'HPQ', 'SLB', 'T', 'ORCL', 'NVDA', 'INTU']

SUBSCRIPTION_MESSAGE = json.dumps({
    "action": "subscribe",
    "bars": tickers,
})

most_recent_minute_data = []

ticker_counter = {}

fresh_data = {}

with open("most-recent-minute.json", "r") as file:
    fresh_data = json.load(file)


async def listen_to_channel():
    # Use an async context manager to connect and automatically close the connection
    async with websockets.connect(URI) as websocket:
        print(f"Connected to {URI}, authenticating...")
        await websocket.send(AUTH_MESSAGE)
        print(websocket.recv())
        print("Subscribing...")
        await websocket.send(SUBSCRIPTION_MESSAGE)
        print("Subscribed. Starting to receive data...")

        # Enter an infinite loop to continuously receive messages
        most_recent_minute_data = []

        ticker_counter = {}



        while True:
            
            try:
                data = await websocket.recv() # Receive data from the server
                # Data is often in JSON format, so parse it
                message = json.loads(data)

                
                if "t" in message[0]:
                    for ticker in message:
                        fresh_data[ticker["S"]] = ticker


                with open("most-recent-minute.json", "w") as file:
                    json.dump(fresh_data, file)
                    
                            

           

                
            except websockets.exceptions.ConnectionClosed:
                print("Connection closed. Reconnecting...")
                break # Exit loop to allow re-connection logic if needed






# Run the asynchronous function
if __name__ == "__main__":
    asyncio.run(listen_to_channel())

# while True:
#     current_second = datetime.now().second
#     if (current_second == 5):
#         print("now")