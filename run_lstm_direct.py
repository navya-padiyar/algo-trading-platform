"""
Direct Python script to run LSTM pipeline without Jupyter.
This avoids the Python314 path issue by running directly.
"""
import sys
import os
import pandas as pd
import yfinance as yf
from lstm_helper import load_portfolio_tickers, filter_to_portfolio, export_lstm_predictions
from lstm_pytorch import train_lstm_pytorch

print("="*70)
print("Running PyTorch LSTM Pipeline (Direct Python Execution)")
print("="*70)

# Flexible date controls
train_end_date = pd.Timestamp("2024-12-31")
test_end_date = pd.Timestamp("2025-12-31")

print(f"\nTraining period: up to {train_end_date}")
print(f"Prediction period: {test_end_date}")

# Load XGBoost portfolio tickers
print("\n" + "="*70)
print("Loading XGBoost Portfolio Tickers")
print("="*70)
portfolio_tickers = load_portfolio_tickers()

if not portfolio_tickers:
    print("\n⚠ No portfolio tickers found. Using default: AAPL")
    print("  Run XGBoost pipeline first: py xgboost_portfolio.py --top_k 20")
    print("  Then run: py export_jsons.py")
    portfolio_tickers = ["AAPL"]  # Fallback
else:
    print(f"\n✓ LSTM will predict prices for {len(portfolio_tickers)} XGBoost-selected stocks")
    print(f"  Portfolio tickers: {portfolio_tickers}")

# Download data
print(f"\n{'='*70}")
print(f"Downloading data for {len(portfolio_tickers)} XGBoost portfolio stocks...")
print(f"{'='*70}")

all_data = []
for ticker in portfolio_tickers:
    try:
        ticker_data = yf.download(ticker, start='2020-01-01', end=None, progress=False)
        
        if ticker_data.empty:
            print(f"  ⚠ No data for {ticker}, skipping")
            continue
        
        ticker_data = ticker_data.reset_index()
        ticker_data['ticker'] = ticker
        ticker_data['date'] = pd.to_datetime(ticker_data['Date'])
        ticker_data = ticker_data[['date', 'ticker', 'Close']].rename(columns={'Close': 'close'})
        all_data.append(ticker_data)
        print(f"  ✓ {ticker}: {len(ticker_data)} rows")
    except Exception as e:
        print(f"  ✗ Error downloading {ticker}: {e}")

# Combine all tickers
df = pd.concat(all_data, ignore_index=True)
df = df.sort_values(['ticker', 'date']).reset_index(drop=True)

print(f"\n✓ Total data: {len(df)} rows across {df['ticker'].nunique()} tickers")
print(f"  Date range: {df['date'].min()} to {df['date'].max()}")

# Filter to portfolio tickers
df = filter_to_portfolio(df, portfolio_tickers)

# Split train/test
df['date'] = pd.to_datetime(df['date'])
df_train = df[df['date'] <= train_end_date].copy()
if test_end_date:
    df_test = df[(df['date'] > train_end_date) & (df['date'] <= test_end_date)].copy()
else:
    df_test = df[df['date'] > train_end_date].copy()

print(f"\n✓ Training data: {len(df_train)} rows")
print(f"✓ Test data: {len(df_test)} rows")

# Train LSTM for each ticker
print(f"\n{'='*70}")
print("Training PyTorch LSTM Models")
print(f"{'='*70}")

all_predictions = []
successful_tickers = []
failed_tickers = []

for ticker in portfolio_tickers:
    print(f"\nProcessing {ticker}...")
    ticker_train = df_train[df_train['ticker'] == ticker].copy()
    ticker_test = df_test[df_test['ticker'] == ticker].copy()
    
    if len(ticker_train) < 60:
        print(f"  ⚠ Insufficient training data ({len(ticker_train)} rows), skipping")
        failed_tickers.append(ticker)
        continue
    
    try:
        # Train and predict
        predictions = train_lstm_pytorch(
            ticker_train['close'].values,
            ticker_test['close'].values if len(ticker_test) > 0 else None,
            sequence_length=60,
            epochs=50,
            batch_size=32
        )
        
        # Create prediction records
        if len(ticker_test) > 0:
            pred_dates = ticker_test['date'].values[:len(predictions)]
        else:
            # Generate future dates if no test data
            last_date = ticker_train['date'].max()
            pred_dates = pd.date_range(start=last_date + pd.Timedelta(days=1), periods=len(predictions), freq='D')
        
        for date, pred in zip(pred_dates, predictions):
            all_predictions.append({
                'date': pd.Timestamp(date).strftime('%Y-%m-%d'),
                'ticker': ticker,
                'prediction': float(pred),
                'confidence': 0.8  # Default confidence
            })
        successful_tickers.append(ticker)
        print(f"  ✓ {ticker}: Generated {len(predictions)} predictions")
    except Exception as e:
        print(f"  ✗ Error processing {ticker}: {e}")
        failed_tickers.append(ticker)

print(f"\n{'='*70}")
print("LSTM Training Summary")
print(f"{'='*70}")
print(f"✓ Successfully trained for {len(successful_tickers)} stocks: {successful_tickers}")
if failed_tickers:
    print(f"⚠ Failed for {len(failed_tickers)} stocks: {failed_tickers}")
print(f"✓ Total predictions: {len(all_predictions)}")

# Export predictions
if len(all_predictions) > 0:
    lstm_preds_df = pd.DataFrame(all_predictions)
    lstm_preds_df = lstm_preds_df.sort_values(['ticker', 'date'])
    lstm_preds_df.to_csv('lstm_preds.csv', index=False)
    
    print(f"\n{'='*70}")
    print("Export Summary")
    print(f"{'='*70}")
    print(f"✓ Exported {len(lstm_preds_df)} predictions to lstm_preds.csv")
    print(f"✓ Predictions for {len(lstm_preds_df['ticker'].unique())} XGBoost portfolio stocks")
    print(f"  Stocks with predictions: {sorted(lstm_preds_df['ticker'].unique().tolist())}")
    print(f"  Date range: {lstm_preds_df['date'].min()} to {lstm_preds_df['date'].max()}")
    print(f"\n✓ Next step: Run 'py export_jsons.py' to create public/lstm_preds.json for frontend")
else:
    print("\n⚠ No predictions generated. Check data and date ranges.")

print("\n" + "="*70)
print("LSTM Pipeline Complete!")
print("="*70)


