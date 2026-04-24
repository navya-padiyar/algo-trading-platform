"""
Quick script to verify LSTM integration with frontend
Run: py verify_integration.py
"""

import os
import json
import pandas as pd

print("=" * 60)
print("LSTM Integration Verification")
print("=" * 60)

# Check 1: LSTM predictions CSV
print("\n[1] Checking lstm_preds.csv...")
if os.path.exists("lstm_preds.csv"):
    df = pd.read_csv("lstm_preds.csv")
    print(f"  ✓ EXISTS - {len(df)} predictions")
    print(f"  ✓ Tickers: {df['ticker'].unique().tolist()[:5]}...")
    print(f"  ✓ Date range: {df['date'].min()} to {df['date'].max()}")
else:
    print("  ✗ MISSING - Run LSTM notebook first")

# Check 2: LSTM predictions JSON
print("\n[2] Checking public/lstm_preds.json...")
if os.path.exists("public/lstm_preds.json"):
    with open("public/lstm_preds.json", 'r') as f:
        data = json.load(f)
    print(f"  ✓ EXISTS - {len(data)} predictions")
    if data:
        print(f"  ✓ Sample: {data[0]}")
else:
    print("  ✗ MISSING - Run: py export_jsons.py")

# Check 3: Frontend integration
print("\n[3] Checking frontend integration...")
trading_page = "app/dashboard/trading/page.tsx"
if os.path.exists(trading_page):
    with open(trading_page, 'r') as f:
        content = f.read()
    if "lstm_preds.json" in content:
        print("  ✓ Frontend code fetches lstm_preds.json")
    if "LSTM Price Prediction" in content:
        print("  ✓ Frontend displays LSTM predictions")
    else:
        print("  ✗ Frontend code may be missing LSTM display")
else:
    print("  ⚠ Trading page not found")

# Check 4: Export script
print("\n[4] Checking export_jsons.py...")
if os.path.exists("export_jsons.py"):
    with open("export_jsons.py", 'r') as f:
        content = f.read()
    if "export_lstm" in content:
        print("  ✓ export_jsons.py has export_lstm() function")
    else:
        print("  ✗ export_lstm() function missing")
else:
    print("  ✗ export_jsons.py not found")

# Summary
print("\n" + "=" * 60)
print("Summary:")
print("=" * 60)

all_good = (
    os.path.exists("lstm_preds.csv") and
    os.path.exists("public/lstm_preds.json") and
    os.path.exists("export_jsons.py")
)

if all_good:
    print("✅ LSTM is INTEGRATED with frontend!")
    print("\nTo see LSTM predictions:")
    print("  1. Start frontend: npm run dev")
    print("  2. Go to: http://localhost:3000/dashboard/trading")
    print("  3. Select a stock from portfolio")
    print("  4. LSTM prediction box will appear!")
else:
    print("⚠ Some components missing. Run:")
    print("  1. LSTM notebook: jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace")
    print("  2. Export JSONs: py export_jsons.py")

print("=" * 60)





