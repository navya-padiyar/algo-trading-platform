# 🎯 Step-by-Step Execution Guide for Presentation

## Prerequisites Check

First, ensure all dependencies are installed:

```powershell
pip install lxml pandas numpy torch xgboost scikit-learn ta yfinance requests
```

## Step-by-Step Execution

### Step 1: Install Missing Dependencies
```powershell
pip install lxml
```

### Step 2: Run Real-Time Predictions (Main Script)
```powershell
python run_realtime_predictions.py
```

**What this does:**
- Updates stock data from yfinance (if needed)
- Runs XGBoost portfolio selection for current date
- Runs LSTM predictions for today (2026-02-04)
- Exports all JSON files to `public/` folder

**Expected output:**
- ✅ Data updated/loaded
- ✅ XGBoost completed
- ✅ LSTM predictions completed
- ✅ JSONs exported

**Time:** ~5-15 minutes (depending on number of stocks)

### Step 3: Verify Files Were Created
```powershell
python test_fixes.py
```

**Check for:**
- ✅ `public/lstm_preds.json` exists
- ✅ `public/portfolio_vs_qqq.json` exists
- ✅ `public/portfolio.json` exists
- ✅ No future dates in data

### Step 4: Start Frontend
```powershell
npm run dev
```

**Wait for:** "Ready on http://localhost:3000"

### Step 5: Open Frontend in Browser
Navigate to: **http://localhost:3000**

### Step 6: Login
- Use any credentials (or check your login setup)
- Navigate to Dashboard

### Step 7: Verify Each Page

#### 📊 Analytics Page (`/dashboard/analytics`)
**What to check:**
- ✅ Portfolio vs QQQ graph displays correctly
- ✅ Dates show current date (2026-02-04), not 2025
- ✅ Both lines (Portfolio and QQQ) are visible
- ✅ Graph is interactive (hover shows values)

**If graph is empty:**
- Check browser console for errors
- Verify `public/portfolio_vs_qqq.json` exists
- Run `python export_jsons.py` again

#### 💹 Trading Page (`/dashboard/trading`)
**What to check:**
- ✅ Select a stock (e.g., AAPL)
- ✅ LSTM Price Prediction panel appears
- ✅ Shows predicted price for today
- ✅ Shows confidence score
- ✅ Date shows current date (2026-02-04)

**If predictions don't show:**
- Check browser console
- Verify `public/lstm_preds.json` exists
- Check that file has data for selected ticker

#### 🤖 Models Page (`/dashboard/models`)
**What to check:**
- ✅ XGBoost Portfolio table shows stocks
- ✅ ML probabilities displayed
- ✅ Technical indicators shown

## Quick Fixes During Presentation

### If LSTM Predictions Don't Show:
```powershell
# Quick fix - regenerate LSTM predictions
python predict_today.py
python export_jsons.py
```
Then refresh browser.

### If Portfolio vs QQQ Graph is Empty:
```powershell
# Quick fix - regenerate comparison
python compare_vs_nasdaq.py
python export_jsons.py
```
Then refresh browser.

### If Data Has Wrong Dates:
```powershell
# Filter out future dates
python -c "import pandas as pd; from datetime import datetime; df = pd.read_csv('ohlcv_multiticker.csv', parse_dates=['date']); today = datetime.now().date(); df = df[df['date'].dt.date <= today]; df.to_csv('ohlcv_multiticker.csv', index=False); print('Fixed dates')"
```

## Complete Presentation Workflow

### Before Presentation:
1. ✅ Install dependencies: `pip install lxml`
2. ✅ Run: `python run_realtime_predictions.py`
3. ✅ Verify: `python test_fixes.py`
4. ✅ Start frontend: `npm run dev`

### During Presentation:
1. **Show Analytics Page:**
   - Point out Portfolio vs QQQ graph
   - Explain real-time predictions
   - Show current date (not 2025)

2. **Show Trading Page:**
   - Select different stocks
   - Show LSTM predictions
   - Explain confidence scores

3. **Show Models Page:**
   - Explain XGBoost portfolio selection
   - Show ML probabilities
   - Explain technical indicators

### If Something Breaks:
- Keep `python export_jsons.py` ready to run
- Keep browser console open to see errors
- Have backup: show static JSON files directly

## Troubleshooting

### Error: "No module named 'lxml'"
```powershell
pip install lxml
```

### Error: "No portfolio data found"
```powershell
python xgboost_portfolio.py --top_k 20
python compare_vs_nasdaq.py
python export_jsons.py
```

### Error: "LSTM predictions not showing"
```powershell
python predict_today.py
python export_jsons.py
```

### Frontend shows old data:
- Hard refresh browser: `Ctrl+Shift+R` (Windows) or `Cmd+Shift+R` (Mac)
- Or clear browser cache

## Presentation Tips

1. **Start with Analytics Page** - Shows the big picture
2. **Then Trading Page** - Shows individual predictions
3. **Finally Models Page** - Shows ML model details

4. **Key Points to Highlight:**
   - ✅ Real-time predictions (current date, not 2025)
   - ✅ LSTM for price prediction
   - ✅ XGBoost for buy/sell signals
   - ✅ Portfolio performance vs benchmark
   - ✅ Confidence scores and metrics

5. **Have Backup:**
   - Screenshots of working pages
   - Static JSON files ready
   - Pre-generated predictions

## Quick Command Reference

```powershell
# Full pipeline (run this first)
python run_realtime_predictions.py

# Individual steps if needed
python xgboost_portfolio.py --top_k 20
python predict_today.py
python compare_vs_nasdaq.py
python export_jsons.py

# Start frontend
npm run dev

# Test everything
python test_fixes.py
```

## Expected File Structure After Running

```
AlgoTrading_Project/
├── public/
│   ├── lstm_preds.json          ✅ LSTM predictions
│   ├── portfolio_vs_qqq.json    ✅ Portfolio comparison
│   ├── portfolio.json           ✅ XGBoost portfolio
│   └── signals.json             ✅ Trading signals
├── lstm_preds.csv               ✅ LSTM predictions (CSV)
├── portfolio_vs_qqq.csv         ✅ Portfolio comparison (CSV)
├── signals_for_tradingview.csv   ✅ XGBoost signals
└── ohlcv_multiticker.csv         ✅ Stock data
```

## Success Indicators

✅ **All working if:**
- Analytics page shows Portfolio vs QQQ graph
- Trading page shows LSTM predictions
- Models page shows XGBoost portfolio
- All dates show 2026-02-04 (current date)
- No errors in browser console

🎉 **Ready for presentation!**

