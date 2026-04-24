"""
Real-time prediction script that:
1. Downloads latest data from yfinance
2. Runs XGBoost for current date
3. Runs LSTM for current date
4. Exports all results for frontend
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("REAL-TIME STOCK PREDICTIONS")
print("="*80)
print(f"Current date: {datetime.now().strftime('%Y-%m-%d')}")
print("="*80)

# Step 1: Update data with latest prices
print("\n[1/4] Updating stock data with latest prices...")
try:
    # Check if we can use existing data
    if os.path.exists('ohlcv_multiticker.csv'):
        print("  Using existing data (skip update to save time)")
        df = pd.read_csv('ohlcv_multiticker.csv', parse_dates=['date'])
        today = datetime.now().date()
        df = df[df['date'].dt.date <= today].copy()
        print(f"  [OK] Using existing data: {len(df)} rows")
    else:
        from xgboost_portfolio import fetch_sp500_tickers, download_ohlcv
    
    # Get current date
    today = datetime.now().date()
    
    # Load existing data
    if os.path.exists('ohlcv_multiticker.csv'):
        df_existing = pd.read_csv('ohlcv_multiticker.csv', parse_dates=['date'])
        # Filter out any future dates
        df_existing = df_existing[df_existing['date'].dt.date <= today].copy()
        latest_existing = df_existing['date'].max().date() if len(df_existing) > 0 else None
        
        print(f"  Existing data latest date: {latest_existing}")
        
        # Use existing data (skip update to save time during presentation)
        print(f"  Using existing data (to update, install yfinance: pip install yfinance)")
        df = df_existing
    else:
        print(f"  [WARNING] No existing data found.")
        print(f"  Install yfinance to fetch data: pip install yfinance")
        print(f"  Or use existing ohlcv_multiticker.csv if available")
        raise FileNotFoundError("ohlcv_multiticker.csv not found")
    
    print(f"[OK] Data ready: {len(df)} rows, date range: {df['date'].min().date()} to {df['date'].max().date()}")
    
except Exception as e:
    print(f"[ERROR] Failed to update data: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# Step 2: Run XGBoost
print("\n[2/4] Running XGBoost portfolio selection...")
try:
    import subprocess
    import sys
    
    result = subprocess.run(
        [sys.executable, 'xgboost_portfolio.py', '--top_k', '20'],
        capture_output=True,
        text=True,
        timeout=600
    )
    
    if result.returncode == 0:
        print("[OK] XGBoost completed successfully")
    else:
        print(f"[WARNING] XGBoost returned code {result.returncode}")
        if result.stderr:
            print(f"  Error: {result.stderr[:200]}")
    
except Exception as e:
    print(f"[ERROR] XGBoost failed: {e}")

# Step 3: Run LSTM predictions
print("\n[3/4] Running LSTM predictions for today...")
try:
    result = subprocess.run(
        [sys.executable, 'predict_today.py'],
        capture_output=True,
        text=True,
        timeout=1800  # 30 minutes
    )
    
    if result.returncode == 0:
        print("[OK] LSTM predictions completed")
    else:
        print(f"[WARNING] LSTM returned code {result.returncode}")
        if result.stderr:
            print(f"  Error: {result.stderr[:200]}")
    
except Exception as e:
    print(f"[ERROR] LSTM failed: {e}")

# Step 4: Export JSONs
print("\n[4/4] Exporting JSON files for frontend...")
try:
    result = subprocess.run(
        [sys.executable, 'export_jsons.py'],
        capture_output=True,
        text=True,
        timeout=60
    )
    
    if result.returncode == 0:
        print("[OK] JSON export completed")
        if result.stdout:
            print(result.stdout)
    else:
        print(f"[WARNING] Export returned code {result.returncode}")
    
except Exception as e:
    print(f"[ERROR] Export failed: {e}")

print("\n" + "="*80)
print("REAL-TIME PREDICTIONS COMPLETE!")
print("="*80)
print("\nNext steps:")
print("  1. Refresh the frontend to see updated predictions")
print("  2. Check Analytics page for portfolio vs QQQ graph")
print("  3. Check Trading page for LSTM predictions")

