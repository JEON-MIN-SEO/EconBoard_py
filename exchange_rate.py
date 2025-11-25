import yfinance as yf
import pandas as pd
import json
from datetime import datetime

tickers = {
    "KRW": "KRW=X",
    "JPY": "JPY=X",
    "EUR": "EUR=X",
    "CNY": "CNY=X"
}

result = {
    "base": "USD",
    "date": str(datetime.today().date()),
    "rates": {}
}

for code, ticker in tickers.items():
    data = yf.download(ticker, period="8d", interval="1d", auto_adjust=False)
    if not data.empty:
        close_today = data['Close'].iloc[-1]
        close_yesterday = data['Close'].iloc[-2]
        close_week = data['Close'].iloc[0]

        # JSON용으로 딕셔너리에 넣기
        result["rates"][code] = {
            "close": round(float(close_today), 4),
            "change_since_yesterday": round(float(close_today - close_yesterday), 4),
            "change_since_week": round(float(close_today - close_week), 4)
        }

# JSON으로 변환해서 출력
print(json.dumps(result))
