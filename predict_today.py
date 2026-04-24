"""
Predict today's stock prices using LSTM and XGBoost models.
This script:
1. Loads historical data from ohlcv_multiticker.csv
2. Trains LSTM on historical data up to yesterday
3. Predicts today's price using LSTM
4. Runs XGBoost to get buy/sell signals for today
5. Displays predictions for all stocks
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Import LSTM functions
from lstm_pytorch import train_lstm_pytorch, LSTMModel, create_sequences, StockDataset
import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from sklearn.preprocessing import MinMaxScaler

print("="*80)
print("STOCK PRICE PREDICTION FOR TODAY")
print("="*80)
print(f"Current date: {datetime.now().strftime('%Y-%m-%d')}")
print("="*80)

# Load data
print("\n[1/5] Loading historical data...")
try:
    df = pd.read_csv('ohlcv_multiticker.csv', parse_dates=['date'])
    df = df.sort_values(['ticker', 'date']).reset_index(drop=True)
    
    # Get the latest date in the data
    latest_date = df['date'].max()
    print(f"[OK] Loaded {len(df):,} rows")
    print(f"[OK] Date range: {df['date'].min().date()} to {latest_date.date()}")
    print(f"[OK] Unique tickers: {df['ticker'].nunique()}")
    print(f"[OK] Latest date in data: {latest_date.date()}")
    
    # Use ACTUAL current date for predictions (not the latest date in CSV)
    from datetime import datetime
    today = pd.Timestamp(datetime.now().date())
    yesterday = today - pd.Timedelta(days=1)
    
    # Filter out any future dates from data (in case CSV has wrong dates)
    df = df[df['date'] <= today].copy()
    
    print(f"\nUsing REAL-TIME prediction date: {today.date()}")
    print(f"Training on data up to: {yesterday.date()}")
    print(f"Note: Filtered out any dates after {today.date()}")
    
except FileNotFoundError:
    print("[ERROR] ohlcv_multiticker.csv not found!")
    print("  Please run: py xgboost_portfolio.py --top_k 20")
    exit(1)

# Get unique tickers - limit to reasonable number for demo
all_tickers = df['ticker'].unique()
print(f"\n[OK] Found {len(all_tickers)} unique tickers")

# Limit to first 20 tickers for faster execution
# Remove this limit to process all tickers
if len(all_tickers) > 20:
    print(f"\n[WARNING] Limiting to first 20 tickers for faster execution")
    print(f"  (Edit the script to process all {len(all_tickers)} tickers)")
    all_tickers = all_tickers[:20]

# ============================================================================
# LSTM PREDICTIONS
# ============================================================================
print("\n" + "="*80)
print("[2/5] LSTM PRICE PREDICTIONS")
print("="*80)

def predict_next_day_price(df_train, time_step=100, epochs=20):
    """Predict next day's price using LSTM"""
    try:
        train_prices = df_train['close'].values.reshape(-1, 1)
        
        # Scale
        scaler = MinMaxScaler(feature_range=(0, 1))
        train_scaled = scaler.fit_transform(train_prices)
        
        # Create sequences for training
        X_train, y_train = create_sequences(train_scaled.flatten(), time_step=time_step)
        
        if len(X_train) == 0:
            return None, None
        
        # Reshape for LSTM
        X_train = X_train.reshape(X_train.shape[0], X_train.shape[1], 1)
        
        # Train model
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        model = LSTMModel(input_size=1, hidden_size=50, num_layers=3, output_size=1)
        model.to(device)
        
        criterion = nn.MSELoss()
        optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
        
        # Training
        train_dataset = StockDataset(X_train, y_train)
        train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
        
        model.train()
        for epoch in range(epochs):
            for batch_X, batch_y in train_loader:
                batch_X = batch_X.to(device)
                batch_y = batch_y.to(device)
                optimizer.zero_grad()
                outputs = model(batch_X)
                loss = criterion(outputs.squeeze(), batch_y)
                loss.backward()
                optimizer.step()
        
        # Predict next day using last 100 days
        last_100 = train_scaled[-time_step:].reshape(1, time_step, 1)
        model.eval()
        with torch.no_grad():
            last_100_tensor = torch.FloatTensor(last_100).to(device)
            pred_scaled = model(last_100_tensor).cpu().numpy()
            latest_pred = scaler.inverse_transform(pred_scaled.reshape(-1, 1))[0, 0]
        
        return latest_pred, scaler
        
    except Exception as e:
        return None, None

lstm_predictions = []

for ticker in all_tickers:
    print(f"\n  Processing {ticker}...")
    
    # Get data for this ticker
    df_ticker = df[df['ticker'] == ticker].copy()
    
    if len(df_ticker) < 150:  # Need at least 150 days for training
        print(f"    [WARNING] Insufficient data ({len(df_ticker)} rows), skipping")
        continue
    
    # Split: train up to yesterday
    df_train = df_ticker[df_ticker['date'] <= yesterday].copy()
    
    if len(df_train) < 100:
        print(f"    [WARNING] Insufficient training data ({len(df_train)} rows), skipping")
        continue
    
    try:
        # Predict next day price
        latest_pred, scaler = predict_next_day_price(df_train, time_step=100, epochs=20)
        
        if latest_pred is None:
            print(f"    [WARNING] Could not generate prediction")
            continue
        
        # Get the actual latest price for comparison
        latest_actual = df_ticker[df_ticker['date'] <= today]['close'].iloc[-1] if len(df_ticker[df_ticker['date'] <= today]) > 0 else None
        
        # Calculate confidence based on training data quality
        confidence = min(0.95, max(0.5, 1.0 - (len(df_train) / 500)))  # More data = higher confidence
        
        lstm_predictions.append({
            'ticker': ticker,
            'date': today.strftime('%Y-%m-%d'),
            'prediction': float(latest_pred),  # Use 'prediction' for frontend compatibility
            'predicted_price': float(latest_pred),  # Keep both for compatibility
            'actual_price': float(latest_actual) if latest_actual is not None else None,
            'prediction_change_pct': ((latest_pred - latest_actual) / latest_actual * 100) if latest_actual is not None else None,
            'confidence': float(confidence)
        })
        
        if latest_actual is not None:
            change_pct = ((latest_pred - latest_actual) / latest_actual) * 100
            print(f"    [OK] Predicted: ${latest_pred:.2f} | Actual: ${latest_actual:.2f} | Change: {change_pct:+.2f}%")
        else:
            print(f"    [OK] Predicted: ${latest_pred:.2f}")
            
    except Exception as e:
        print(f"    [ERROR] Error: {str(e)}")
        continue

print(f"\n[OK] LSTM predictions generated for {len(lstm_predictions)} stocks")

# ============================================================================
# XGBOOST SIGNALS
# ============================================================================
print("\n" + "="*80)
print("[3/5] XGBOOST BUY/SELL SIGNALS")
print("="*80)

print("\n  Training XGBoost model on all data...")
latest_signals = pd.DataFrame()
try:
    # Prepare data for XGBoost (needs MultiIndex)
    df_xgb = df.set_index(['date', 'ticker']).sort_index()
    
    # Import XGBoost functions
    from xgboost_portfolio import walk_forward_train
    
    # Train XGBoost model
    model_xgb, df_feat = walk_forward_train(df_xgb, n_splits=3)
    
    # Get latest signals for today
    latest_signals = df_feat.groupby('ticker').tail(1).reset_index()
    latest_signals = latest_signals[latest_signals['date'] <= today]
    
    print(f"[OK] XGBoost model trained")
    print(f"[OK] Generated signals for {len(latest_signals)} stocks")
    
except ImportError as e:
    print(f"[WARNING] XGBoost dependencies not available: {str(e)}")
    print(f"  Install with: pip install ta")
    print(f"  Continuing with LSTM predictions only...")
except Exception as e:
    print(f"[WARNING] Error training XGBoost: {str(e)}")
    print(f"  Continuing with LSTM predictions only...")

# ============================================================================
# COMBINE RESULTS
# ============================================================================
print("\n" + "="*80)
print("[4/5] COMBINING PREDICTIONS")
print("="*80)

# Convert LSTM predictions to DataFrame
df_lstm = pd.DataFrame(lstm_predictions)

# Merge with XGBoost signals
if not latest_signals.empty:
    latest_signals_flat = latest_signals.reset_index()[['ticker', 'ml_prob', 'close', 'rsi_14', 'sma_20', 'sma_50', 'macd_line', 'macd_signal']]
    df_results = df_lstm.merge(latest_signals_flat, on='ticker', how='left')
else:
    df_results = df_lstm.copy()
    df_results['ml_prob'] = None
    df_results['rsi_14'] = None
    df_results['sma_20'] = None
    df_results['sma_50'] = None

# ============================================================================
# DISPLAY RESULTS
# ============================================================================
print("\n" + "="*80)
print("[5/5] TODAY'S PREDICTIONS SUMMARY")
print("="*80)

if len(df_results) == 0:
    print("\n[WARNING] No predictions generated. Check data availability.")
else:
    # Sort by predicted price change (if available) or XGBoost probability
    if 'prediction_change_pct' in df_results.columns:
        df_results = df_results.sort_values('prediction_change_pct', ascending=False, na_position='last')
    elif 'ml_prob' in df_results.columns:
        df_results = df_results.sort_values('ml_prob', ascending=False, na_position='last')
    
    print(f"\nPredictions for {len(df_results)} stocks on {today.date()}")
    print("\n" + "-"*80)
    
    # Display detailed results
    print("\nDETAILED PREDICTIONS:")
    print("-"*80)
    
    for idx, row in df_results.iterrows():
        ticker = row['ticker']
        pred = row['predicted_price']
        actual = row.get('actual_price', None)
        change = row.get('prediction_change_pct', None)
        prob = row.get('ml_prob', None)
        
        print(f"\n{ticker}:")
        print(f"  LSTM Predicted Price: ${pred:.2f}")
        if pd.notna(actual):
            print(f"  Actual Price: ${actual:.2f}")
        if pd.notna(change):
            print(f"  Predicted Change: {change:+.2f}%")
        if pd.notna(prob):
            print(f"  XGBoost Buy Signal: {prob:.2%} (higher = stronger buy)")
    
    print("\n" + "-"*80)
    print("\nTOP 10 PREDICTIONS (by predicted price increase):")
    print("-"*80)
    
    if 'prediction_change_pct' in df_results.columns:
        top_10 = df_results.nlargest(10, 'prediction_change_pct')[['ticker', 'predicted_price', 'actual_price', 'prediction_change_pct', 'ml_prob']]
        print(f"{'Ticker':<8} | {'Predicted':>12} | {'Actual':>12} | {'Change %':>10} | {'XGB Prob':>10}")
        print("-"*80)
        for idx, row in top_10.iterrows():
            ticker = row['ticker']
            pred = row['predicted_price']
            actual = row.get('actual_price', None)
            change = row.get('prediction_change_pct', None)
            prob = row.get('ml_prob', None)
            
            actual_str = f"${actual:.2f}" if pd.notna(actual) else "N/A"
            change_str = f"{change:+.2f}%" if pd.notna(change) else "N/A"
            prob_str = f"{prob:.2%}" if pd.notna(prob) else "N/A"
            
            print(f"{ticker:<8} | ${pred:>10.2f} | {actual_str:>12} | {change_str:>10} | {prob_str:>10}")
    
    print("\n" + "-"*80)
    print("\nINTERPRETATION:")
    print("  - Predicted Price: LSTM model's prediction for today's closing price")
    print("  - Actual Price: Latest available closing price in the data")
    print("  - Change %: Predicted percentage change from actual price")
    print("  - XGB Prob: XGBoost buy signal probability (higher = stronger buy signal)")
    print("\n" + "="*80)

# Save results
output_file = f"predictions_today_{today.strftime('%Y%m%d')}.csv"
df_results.to_csv(output_file, index=False)
print(f"\n[OK] Results saved to: {output_file}")

# Also save in lstm_preds format for frontend
if 'prediction' in df_results.columns or 'predicted_price' in df_results.columns:
    lstm_export = df_results[['date', 'ticker', 'prediction' if 'prediction' in df_results.columns else 'predicted_price', 'confidence']].copy()
    if 'predicted_price' in lstm_export.columns and 'prediction' not in lstm_export.columns:
        lstm_export = lstm_export.rename(columns={'predicted_price': 'prediction'})
    lstm_export.to_csv('lstm_preds.csv', index=False)
    print(f"[OK] Also saved to lstm_preds.csv for frontend compatibility")

print("\n" + "="*80)
print("PREDICTION COMPLETE!")
print("="*80)
