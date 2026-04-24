import pandas as pd
import numpy as np
from xgboost import XGBClassifier
import ta
from sklearn.preprocessing import StandardScaler
import argparse
import yfinance as yf
import requests

# ------------ Config ------------
N_FORWARD = 3           # predict 3 bars ahead
THRESH = 0.003          # 0.3%
TOP_K = 20              # default portfolio size cap (override via CLI)
PROB_BUY = 0.55         # entry threshold (softened from 0.65)
PROB_EXIT = 0.40        # exit threshold

FEATURE_COLS = [
    "rsi_14","macd_line","macd_signal","sma_20","sma_50","atr_14",
    "close_minus_sma20","close_minus_sma50","high_low_range",
    "close_open_range","volume_change_pct",
    "rsi_14_l1","rsi_14_l2","macd_line_l1","ret_1_l1","ret_1_l2",
]

def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # compute per-ticker to avoid cross-ticker leakage/giant SMAs
    def _per_ticker(g: pd.DataFrame) -> pd.DataFrame:
        g = g.copy()
        g["rsi_14"] = ta.momentum.rsi(g["close"], window=14)
        macd = ta.trend.MACD(g["close"])
        g["macd_line"] = macd.macd()
        g["macd_signal"] = macd.macd_signal()
        g["sma_20"] = g["close"].rolling(20).mean()
        g["sma_50"] = g["close"].rolling(50).mean()
        g["atr_14"] = ta.volatility.average_true_range(g["high"], g["low"], g["close"], window=14)

        g["close_minus_sma20"] = g["close"] - g["sma_20"]
        g["close_minus_sma50"] = g["close"] - g["sma_50"]
        g["high_low_range"] = g["high"] - g["low"]
        g["close_open_range"] = g["close"] - g["open"]
        g["volume_change_pct"] = g["volume"].pct_change()

        g["ret_1"] = g["close"].pct_change(1)
        g["ret_2"] = g["close"].pct_change(2)

        g["rsi_14_l1"] = g["rsi_14"].shift(1)
        g["rsi_14_l2"] = g["rsi_14"].shift(2)
        g["macd_line_l1"] = g["macd_line"].shift(1)
        g["ret_1_l1"] = g["ret_1"].shift(1)
        g["ret_1_l2"] = g["ret_1"].shift(2)
        return g

    df = df.groupby(level=1, group_keys=False).apply(_per_ticker)
    return df

def add_target(df: pd.DataFrame, N=N_FORWARD, thresh=THRESH) -> pd.DataFrame:
    df = df.copy()
    future_close = df["close"].shift(-N)
    df["target"] = (future_close > df["close"] * (1 + thresh)).astype(int)
    return df

def walk_forward_train(df: pd.DataFrame, n_splits: int = 5):
    df = add_features(df)
    df = add_target(df)
    df = df.dropna()
    scaler = StandardScaler()
    X = scaler.fit_transform(df[FEATURE_COLS].values)
    y = df["target"].values

    n = len(df)
    fold = n // (n_splits + 1)
    for i in range(n_splits):
        tr_end = fold * (i + 1)
        va_end = fold * (i + 2)
        X_train, y_train = X[:tr_end], y[:tr_end]
        X_val, y_val = X[tr_end:va_end], y[tr_end:va_end]
        model = XGBClassifier(
            objective="binary:logistic",
            n_estimators=200,
            max_depth=4,
            learning_rate=0.05,
            subsample=0.8,
            colsample_bytree=0.8,
            eval_metric="logloss",
            n_jobs=-1,
        )
        model.fit(X_train, y_train)
    final_model = XGBClassifier(
        objective="binary:logistic",
        n_estimators=200,
        max_depth=4,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        eval_metric="logloss",
        n_jobs=-1,
    )
    final_model.fit(X, y)
    df["ml_prob"] = final_model.predict_proba(X)[:, 1]
    return final_model, df


def fetch_sp500_tickers() -> list:
    """Scrape S&P 500 tickers from Wikipedia (same approach as unsupervised notebook)."""
    url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
    headers = {"User-Agent": "Mozilla/5.0"}
    tables = pd.read_html(requests.get(url, headers=headers).text)
    for tbl in tables:
        if "Symbol" in tbl.columns:
            return tbl["Symbol"].tolist()
    raise RuntimeError("Could not fetch S&P 500 tickers")


def download_ohlcv(tickers: list, period: str = "2y", interval: str = "1d") -> pd.DataFrame:
    """Download OHLCV for a list of tickers and return MultiIndex (date, ticker)."""
    data = yf.download(
        tickers=tickers,
        period=period,
        interval=interval,
        auto_adjust=False,
        progress=False,
        group_by="ticker",
    )
    frames = []
    if isinstance(data.columns, pd.MultiIndex):
        for t in tickers:
            if t not in data.columns.get_level_values(0):
                continue
            df_t = data[t].copy()
            df_t.columns = [c.lower() for c in df_t.columns]
            df_t = df_t.reset_index()
            if "Date" in df_t.columns:
                df_t = df_t.rename(columns={"Date": "date"})
            df_t["ticker"] = t
            frames.append(df_t)
    else:
        # Single-ticker download returns flat columns
        if not tickers:
            raise RuntimeError("No tickers provided")
        t = tickers[0]
        df_t = data.copy()
        df_t.columns = [c.lower() for c in df_t.columns]
        df_t = df_t.reset_index()
        if "Date" in df_t.columns:
            df_t = df_t.rename(columns={"Date": "date"})
        df_t["ticker"] = t
        frames.append(df_t)
    if not frames:
        raise RuntimeError("No data downloaded for given tickers")
    df_all = pd.concat(frames, ignore_index=True)
    df_all = df_all.dropna(subset=["open", "high", "low", "close", "volume"])
    df_all = df_all.set_index(["date", "ticker"]).sort_index()
    return df_all

def pick_portfolio(df: pd.DataFrame, top_k=TOP_K):
    latest = df.groupby("ticker").tail(1).reset_index()
    # Debug: show top candidates by probability
    debug_top = latest.nlargest(10, "ml_prob")[["ticker", "ml_prob", "close", "sma_50", "rsi_14", "macd_line", "macd_signal"]]
    print("\nTop 10 by ml_prob (before rule filters):")
    print(debug_top.to_string(index=False))

    mask = (
        (latest["ml_prob"] > PROB_BUY)
        & (latest["close"] > latest["sma_50"])
        & (latest["rsi_14"].between(40, 75))
        & (latest["macd_line"] > latest["macd_signal"])
    )
    candidates = latest[mask].copy()
    portfolio = candidates.nlargest(top_k, "ml_prob")

    # Fallback: if empty, take top_k by probability only (no rule filter)
    if portfolio.empty:
        print("\nNo symbols passed the strict rule filters. Using top-k by probability only.")
        portfolio = latest.nlargest(top_k, "ml_prob")

    return portfolio[["ticker", "ml_prob", "close", "sma_50", "rsi_14", "macd_line", "macd_signal"]]

def save_signals(df_feat: pd.DataFrame):
    out = df_feat.reset_index()[["date","ticker","close","ml_prob","rsi_14","sma_20","sma_50","macd_line","macd_signal","atr_14"]]
    out.to_csv("signals_for_tradingview.csv", index=False)
    print("Wrote signals_for_tradingview.csv")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--top_k", type=int, default=TOP_K, help="Max portfolio size")
    parser.add_argument("--csv", type=str, default="ohlcv_multiticker.csv", help="Path to OHLCV CSV (if absent, fetch S&P500)")
    parser.add_argument("--period", type=str, default="2y", help="yfinance period, e.g. 1y,2y,5y,max")
    parser.add_argument("--interval", type=str, default="1d", help="yfinance interval, e.g. 1d,1h,30m")
    args = parser.parse_args()

    top_k = args.top_k
    csv_path = args.csv

    try:
        # Expecting MultiIndex (date, ticker) with columns: open, high, low, close, volume
        df = pd.read_csv(csv_path, parse_dates=["date"])
        df = df.set_index(["date", "ticker"]).sort_index()
        print(f"Loaded existing CSV: {csv_path}")
    except FileNotFoundError:
        print(f"{csv_path} not found. Fetching S&P 500 tickers and downloading OHLCV ...")
        tickers = fetch_sp500_tickers()
        df = download_ohlcv(tickers, period=args.period, interval=args.interval)
        df.reset_index().to_csv(csv_path, index=False)
        print(f"Saved fresh OHLCV to {csv_path} with {len(df)} rows.")

    model, df_feat = walk_forward_train(df)
    portfolio = pick_portfolio(df_feat, top_k=top_k)
    save_signals(df_feat)

    print(f"Top portfolio (size capped at {top_k}):")
    print(portfolio)