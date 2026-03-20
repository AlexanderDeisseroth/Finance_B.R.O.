import requests
import json
from datetime import datetime, timedelta, timezone



tickers = ['BX', 'IGV', 'SPY', 'WMT', 'PYPL', 'AMD', 'AXP', 'FRSH', 'GLW', 'XLU', 'DKNG', 'QQQ', 'DOW', 'XYZ', 'AMZN', 'SCHW', 'XOM', 'UNH', 'FLG', 'SOXL', 'TFC', 'IVZ', 'HL', 'IWM', 'CPNG', 'FITB', 'O', 'RUN', 'CIFR', 'PSKY', 'APLD', 'ASTS', 'XLK', 'CFG', 'WFC', 'MSFT', 'USB', 'NCLH', 'NOW', 'AVGO', 'SO', 'BYND', 'TQQQ', 'BAC', 'AG', 'COMP', 'IAG', 'VG', 'CRM', 'NEE', 'XLF', 'KO', 'TTD', 'GOOGL', 'WBD', 'XLE', 'AAPL', 'TSLA', 'FIGS', 'RSP', 'IREN', 'CMCSA', 'TSLL', 'KRE', 'XLI', 'NFLX', 'JAAA', 'INTC', 'RKT', 'SLV', 'HPE', 'SQQQ', 'FCX', 'VZ', 'HPQ', 'SLB', 'T', 'ORCL', 'NVDA', 'INTU']

lookback_time = 1

almost_fresh_tickers = {}

while len(tickers) > 0:
    print(tickers)
    tickers_str = ",".join(tickers)

    current_time_utc = datetime.now(timezone.utc)

    time_minus_delta = current_time_utc - timedelta(minutes=lookback_time)

    time_minus_almost_delta = current_time_utc - timedelta(minutes=lookback_time-1)

    formatted_start = time_minus_delta.strftime('%Y-%m-%dT%H:%M:00Z')

    formatted_end = time_minus_almost_delta.strftime('%Y-%m-%dT%H:%M:00Z')



    print(formatted_start)
    print(formatted_end)

    url = f"https://data.alpaca.markets/v2/stocks/bars?symbols={tickers_str}&timeframe=1Min&start={formatted_start}&end={formatted_end}&limit=1000&adjustment=raw&feed=iex&sort=desc"


    headers = {
        "accept": "application/json",
        "APCA-API-KEY-ID": "PKED2N5P6KFDMPZN2NEY5DE7MN",
        "APCA-API-SECRET-KEY": "3WSTkx2TS9SaCTqr6ohBeYQdaLFgsFMCrCowkufRAN5C"
    }

    response = requests.get(url, headers=headers)

    res_parsed = json.loads(response.text)["bars"]
    print(res_parsed)
    

    for ticker in res_parsed.keys():
        if ticker in tickers:
            almost_fresh_tickers[tickers.pop(tickers.index(ticker))] = res_parsed[ticker]
    print(almost_fresh_tickers)
    
    lookback_time += 1




# print(len(json.loads(response.text)["bars"]))

with open("most-recent-minute.json", "w") as file:
    json.dump(almost_fresh_tickers, file)
