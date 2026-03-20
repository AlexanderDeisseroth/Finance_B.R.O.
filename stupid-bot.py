from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest, LimitOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce
import random
import json
import schedule
import time


trading_client = TradingClient('PKED2N5P6KFDMPZN2NEY5DE7MN', '3WSTkx2TS9SaCTqr6ohBeYQdaLFgsFMCrCowkufRAN5C', paper=True)
def make_trades():
    most_recent_minute = {}

    with open("most-recent-minute.json", "r") as file:
        most_recent_minute = json.load(file)

    stocks_to_buy = []
    while len(stocks_to_buy) < 2:
        choice = random.choice(list(most_recent_minute.keys()))
        if choice not in stocks_to_buy:
            stocks_to_buy.append(choice)

    print(stocks_to_buy)

    for i in stocks_to_buy: 
        market_order_data = MarketOrderRequest(
                        symbol=i,
                        qty=1,
                        side=OrderSide.BUY,
                        time_in_force=TimeInForce.DAY
                        )
        # print(market_order_data)
        market_order = trading_client.submit_order(
                    order_data=market_order_data
                )
        # print(market_order)
    
    portfolio = trading_client.get_all_positions()

    max_pl = portfolio[0].unrealized_plpc
    max_pl_symbol = portfolio[0].symbol
    max_pl_shares = portfolio[0].qty_available

    for i in range(1,len(portfolio)):
        if portfolio[i].unrealized_plpc > max_pl:
            max_pl = portfolio[i].unrealized_plpc
            max_pl_symbol = portfolio[i].symbol
            max_pl_shares = portfolio[i].qty_available
    


# schedule.every().minute.at(":10").do(make_trades)


# while True:
#     schedule.run_pending()
#     time.sleep(1)


portfolio = trading_client.get_all_positions()
# aapl_position = trading_client.get_open_position('INTU')

max_pl = portfolio[0].unrealized_plpc
max_pl_symbol = portfolio[0].symbol
max_pl_shares = portfolio[0].qty_available

for i in range(1,len(portfolio)):
    if portfolio[i].unrealized_plpc > max_pl:
        max_pl = portfolio[i].unrealized_plpc
        max_pl_symbol = portfolio[i].symbol
        max_pl_shares = portfolio[i].qty_available


print(max_pl, max_pl_symbol, max_pl_shares)
