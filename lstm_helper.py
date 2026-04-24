"""
Helper functions for LSTM notebook to:
1. Load XGBoost portfolio tickers
2. Filter data to portfolio stocks
3. Export predictions for frontend
"""

import pandas as pd
import os


def load_portfolio_tickers():
    """
    Load tickers from XGBoost portfolio.
    Returns list of ticker symbols.
    """
    portfolio_path = "public/portfolio.json"
    if not os.path.exists(portfolio_path):
        print(f"⚠ {portfolio_path} not found. Run XGBoost pipeline first:")
        print("  py xgboost_portfolio.py --top_k 20")
        print("  py export_jsons.py")
        return []
    
    portfolio = pd.read_json(portfolio_path)
    tickers = portfolio["ticker"].unique().tolist()
    print(f"✓ Loaded {len(tickers)} tickers from XGBoost portfolio: {tickers[:10]}...")
    return tickers


def filter_to_portfolio(df, tickers):
    """
    Filter DataFrame to only include XGBoost portfolio tickers.
    
    Args:
        df: DataFrame with 'ticker' column
        tickers: List of ticker symbols to keep
    
    Returns:
        Filtered DataFrame
    """
    if 'ticker' not in df.columns:
        print("⚠ DataFrame missing 'ticker' column")
        return df
    
    original_count = len(df)
    df_filtered = df[df["ticker"].isin(tickers)].copy()
    filtered_count = len(df_filtered)
    
    print(f"✓ Filtered from {original_count} to {filtered_count} rows")
    print(f"  Tickers in filtered data: {df_filtered['ticker'].unique().tolist()}")
    
    return df_filtered


def export_lstm_predictions(pred_dates, pred_tickers, pred_prices, confidences=None):
    """
    Export LSTM predictions to CSV for frontend.
    
    Args:
        pred_dates: List/array of prediction dates
        pred_tickers: List/array of ticker symbols
        pred_prices: List/array of predicted prices
        confidences: Optional list/array of confidence scores
    """
    lstm_preds = pd.DataFrame({
        "date": pd.to_datetime(pred_dates),
        "ticker": pred_tickers,
        "prediction": pred_prices,
    })
    
    if confidences is not None:
        lstm_preds["confidence"] = confidences
    else:
        # Default confidence if not provided
        lstm_preds["confidence"] = 0.8
    
    lstm_preds = lstm_preds.sort_values(["ticker", "date"])
    lstm_preds.to_csv("lstm_preds.csv", index=False)
    
    print(f"✓ Exported {len(lstm_preds)} predictions to lstm_preds.csv")
    print(f"  Date range: {lstm_preds['date'].min()} to {lstm_preds['date'].max()}")
    print(f"  Tickers: {lstm_preds['ticker'].unique().tolist()}")
    print(f"  Preview:")
    print(lstm_preds.head(10))


if __name__ == "__main__":
    # Test loading portfolio tickers
    tickers = load_portfolio_tickers()
    if tickers:
        print(f"\nPortfolio tickers: {tickers}")


