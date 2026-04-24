import os
import pandas as pd


PUBLIC_DIR = "public"


def ensure_public():
    os.makedirs(PUBLIC_DIR, exist_ok=True)


def export_portfolio():
    """Export latest-per-ticker snapshot as portfolio.json (fallback if portfolio.csv not present)."""
    if os.path.exists("portfolio.csv"):
        df = pd.read_csv("portfolio.csv")
        df.to_json(os.path.join(PUBLIC_DIR, "portfolio.json"), orient="records")
        print("Wrote portfolio.json from portfolio.csv")
        return
    if not os.path.exists("signals_for_tradingview.csv"):
        print("Skip portfolio export: signals_for_tradingview.csv not found")
        return
    s = pd.read_csv("signals_for_tradingview.csv", parse_dates=["date"])
    latest = s.sort_values("date").groupby("ticker").tail(1)
    latest.to_json(os.path.join(PUBLIC_DIR, "portfolio.json"), orient="records", date_format="iso")
    print("Wrote portfolio.json from signals_for_tradingview.csv (latest per ticker)")


def export_signals():
    if not os.path.exists("signals_for_tradingview.csv"):
        print("Skip signals export: signals_for_tradingview.csv not found")
        return
    s = pd.read_csv("signals_for_tradingview.csv", parse_dates=["date"])
    s.to_json(os.path.join(PUBLIC_DIR, "signals.json"), orient="records", date_format="iso")
    print("Wrote signals.json")


def export_vs_qqq():
    if not os.path.exists("portfolio_vs_qqq.csv"):
        print("Skip portfolio_vs_qqq export: portfolio_vs_qqq.csv not found")
        return
    df = pd.read_csv("portfolio_vs_qqq.csv", parse_dates=["date"])
    # Filter out future dates
    from datetime import datetime
    today = datetime.now().date()
    df = df[pd.to_datetime(df['date']).dt.date <= today].copy()
    # Ensure date is formatted as string for JSON
    df['date'] = df['date'].dt.strftime('%Y-%m-%d')
    # Ensure numeric columns are properly formatted
    df['portfolio_eq'] = df['portfolio_eq'].round(4)
    df['qqq_eq'] = df['qqq_eq'].round(4)
    # Sort by date
    df = df.sort_values('date').reset_index(drop=True)
    df.to_json(os.path.join(PUBLIC_DIR, "portfolio_vs_qqq.json"), orient="records", date_format="iso")
    print(f"Wrote portfolio_vs_qqq.json ({len(df)} records, date range: {df['date'].min()} to {df['date'].max()})")


def export_unsupervised():
    """Optional: export unsupervised strategy vs benchmark if CSV is present."""
    if not os.path.exists("unsupervised_vs_spy.csv"):
        print("Skip unsupervised export: unsupervised_vs_spy.csv not found")
        return
    df = pd.read_csv("unsupervised_vs_spy.csv", parse_dates=["date"])
    df.to_json(os.path.join(PUBLIC_DIR, "unsupervised_vs_spy.json"), orient="records", date_format="iso")
    print("Wrote unsupervised_vs_spy.json")


def export_lstm():
    if not os.path.exists("lstm_preds.csv"):
        print("Skip lstm export: lstm_preds.csv not found")
        # Also check for predictions_today CSV
        import glob
        today_files = glob.glob("predictions_today_*.csv")
        if today_files:
            latest_file = max(today_files)
            print(f"Found {latest_file}, converting to lstm_preds format...")
            df = pd.read_csv(latest_file, parse_dates=["date"])
            # Convert to expected format
            if 'predicted_price' in df.columns:
                df = df.rename(columns={'predicted_price': 'prediction'})
            if 'ticker' in df.columns:
                df = df[['date', 'ticker', 'prediction']].copy()
            df['confidence'] = 0.8  # Default confidence
            df.to_json(os.path.join(PUBLIC_DIR, "lstm_preds.json"), orient="records", date_format="iso")
            print(f"Wrote lstm_preds.json from {latest_file}")
            return
        return
    df = pd.read_csv("lstm_preds.csv", parse_dates=["date"])
    # Filter out future dates
    from datetime import datetime
    today = datetime.now().date()
    df = df[pd.to_datetime(df['date']).dt.date <= today].copy()
    # Ensure proper format
    if 'prediction' not in df.columns and 'predicted_price' in df.columns:
        df = df.rename(columns={'predicted_price': 'prediction'})
    df.to_json(os.path.join(PUBLIC_DIR, "lstm_preds.json"), orient="records", date_format="iso")
    print(f"Wrote lstm_preds.json ({len(df)} records)")


if __name__ == "__main__":
    ensure_public()
    export_portfolio()
    export_signals()
    export_vs_qqq()
    export_unsupervised()
    export_lstm()
    print("Done exporting JSONs to /public")

