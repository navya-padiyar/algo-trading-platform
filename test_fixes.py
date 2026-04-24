"""Quick test to verify all fixes are working"""
import pandas as pd
from datetime import datetime

print("Testing Fixes...")
print("="*60)

# Test 1: Check for future dates
print("\n1. Checking for future dates in data...")
try:
    df = pd.read_csv('ohlcv_multiticker.csv', parse_dates=['date'])
    today = datetime.now().date()
    future_dates = df[df['date'].dt.date > today]
    print(f"   Future dates found: {len(future_dates)}")
    print(f"   Date range: {df['date'].min().date()} to {df['date'].max().date()}")
    print(f"   Current date: {today}")
    if len(future_dates) > 0:
        print(f"   [WARNING] Found {len(future_dates)} future dates!")
    else:
        print(f"   [OK] No future dates found")
except Exception as e:
    print(f"   [ERROR] {e}")

# Test 2: Check JSON files
print("\n2. Checking JSON files...")
import os
json_files = [
    'public/lstm_preds.json',
    'public/portfolio_vs_qqq.json',
    'public/portfolio.json'
]

for json_file in json_files:
    if os.path.exists(json_file):
        try:
            import json
            with open(json_file, 'r') as f:
                data = json.load(f)
            print(f"   [OK] {json_file} exists ({len(data)} records)")
            
            # Check dates if it's a list of dicts
            if isinstance(data, list) and len(data) > 0 and 'date' in data[0]:
                dates = [d['date'] for d in data if 'date' in d]
                if dates:
                    print(f"      Date range: {min(dates)} to {max(dates)}")
        except Exception as e:
            print(f"   [ERROR] {json_file}: {e}")
    else:
        print(f"   [MISSING] {json_file}")

# Test 3: Check CSV files
print("\n3. Checking CSV files...")
csv_files = [
    'lstm_preds.csv',
    'portfolio_vs_qqq.csv',
    'signals_for_tradingview.csv'
]

for csv_file in csv_files:
    if os.path.exists(csv_file):
        try:
            df = pd.read_csv(csv_file, parse_dates=['date'] if 'date' in pd.read_csv(csv_file, nrows=1).columns else [])
            print(f"   [OK] {csv_file} exists ({len(df)} rows)")
            if 'date' in df.columns:
                today = datetime.now().date()
                future = df[pd.to_datetime(df['date']).dt.date > today]
                if len(future) > 0:
                    print(f"      [WARNING] Contains {len(future)} future dates")
                else:
                    print(f"      [OK] No future dates")
        except Exception as e:
            print(f"   [ERROR] {csv_file}: {e}")
    else:
        print(f"   [MISSING] {csv_file}")

print("\n" + "="*60)
print("Test Complete!")
print("="*60)
print("\nTo run real-time predictions:")
print("  python run_realtime_predictions.py")

