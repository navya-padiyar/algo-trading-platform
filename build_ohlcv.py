import yfinance as yf
import pandas as pd

tickers = ["AAPL","MSFT","AMZN","GOOGL","META"]  # add/remove as needed
data = yf.download(tickers, period="2y", interval="1d", auto_adjust=False)

rows = []
for dt, row in data.iterrows():
    for t in tickers:
        rows.append({
            "date": dt,
            "ticker": t,
            "open": row[("Open", t)],
            "high": row[("High", t)],
            "low": row[("Low", t)],
            "close": row[("Close", t)],
            "volume": row[("Volume", t)],
        })

df = pd.DataFrame(rows).dropna()
df.to_csv("ohlcv_multiticker.csv", index=False)
print("Wrote ohlcv_multiticker.csv with", len(df), "rows")