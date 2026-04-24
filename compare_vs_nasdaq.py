import pandas as pd
import yfinance as yf
import numpy as np

CSV_PATH = "signals_for_tradingview.csv"
PROB_BUY = 0.55
PROB_EXIT = 0.40

# Load signals
s = pd.read_csv(CSV_PATH, parse_dates=["date"])
# Use latest bar per ticker to pick portfolio weights (equal-weight top 5)
latest = s.sort_values("date").groupby("ticker").tail(1)
latest = latest.nlargest(5, "ml_prob")  # already softened in the script
tickers = latest["ticker"].tolist()

# Build a simple daily equity curve: long when rule passes, flat otherwise
def run_strategy(df):
    df = df.sort_values("date")
    df["signal"] = (
        (df["ml_prob"] > PROB_BUY)
        & (df["close"] > df["sma_50"])
        & (df["rsi_14"].between(40, 75))
        & (df["macd_line"] > df["macd_signal"])
    ).astype(int)
    df["ret"] = df["close"].pct_change().fillna(0)
    df["strat_ret"] = df["signal"].shift(1).fillna(0) * df["ret"]
    df["strat_eq"] = (1 + df["strat_ret"]).cumprod()
    return df[["date","ticker","strat_eq"]]

parts = []
for t in tickers:
    df_t = s[s["ticker"] == t].copy()
    parts.append(run_strategy(df_t))
eq = pd.concat(parts)
# Equal-weight across tickers by date
eq_port = eq.pivot(index="date", columns="ticker", values="strat_eq").ffill()
eq_port = eq_port.fillna(1.0)
eq_port["portfolio_eq"] = eq_port.mean(axis=1)

# QQQ benchmark - use current date, not future dates
from datetime import datetime
today = datetime.now().date()
qqq = yf.download("QQQ", start=eq_port.index.min(), end=today)

# Handle MultiIndex columns from yfinance
if isinstance(qqq.columns, pd.MultiIndex):
    qqq.columns = qqq.columns.get_level_values(0)

# Fallback if Adj Close is missing
price_col = "Adj Close" if "Adj Close" in qqq.columns else "Close" if "Close" in qqq.columns else None
if price_col is None or qqq.empty:
    raise ValueError(f"QQQ download returned no price column. Columns: {qqq.columns}")

qqq["ret"] = qqq[price_col].pct_change().fillna(0)
qqq["qqq_eq"] = (1 + qqq["ret"]).cumprod()
bench = qqq[["qqq_eq"]].reindex(eq_port.index).ffill()

# Join and save
out = eq_port[["portfolio_eq"]].join(bench, how="inner")
out = out.reset_index()  # Reset index so date becomes a column
out.to_csv("portfolio_vs_qqq.csv", index=False)
print("=" * 60)
print("BACKTEST RESULTS: Portfolio vs QQQ")
print("=" * 60)
print(f"\nDate Range: {out['date'].min()} to {out['date'].max()}")
print(f"Total Days: {len(out)}")
print(f"\nFinal Portfolio Equity: {out['portfolio_eq'].iloc[-1]:.4f}")
print(f"Final QQQ Equity: {out['qqq_eq'].iloc[-1]:.4f}")
print(f"\nPortfolio Return: {(out['portfolio_eq'].iloc[-1] - 1) * 100:.2f}%")
print(f"QQQ Return: {(out['qqq_eq'].iloc[-1] - 1) * 100:.2f}%")
print(f"\nOutperformance: {(out['portfolio_eq'].iloc[-1] - out['qqq_eq'].iloc[-1]) * 100:.2f}%")
print("\nLast 5 days:")
print(out[['date', 'portfolio_eq', 'qqq_eq']].tail())
print("\n" + "=" * 60)
print("Saved portfolio_vs_qqq.csv")
print("=" * 60)