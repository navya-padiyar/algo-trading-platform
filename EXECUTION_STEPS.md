# 🚀 EXECUTION STEPS FOR PRESENTATION

## ⚡ Quick Start (3 Steps)

### Step 1: Install Dependencies (Already Done ✅)
```powershell
pip install lxml
```
**Status:** ✅ Already installed

### Step 2: Run Real-Time Predictions
```powershell
python run_realtime_predictions.py
```

**What happens:**
1. Updates stock data (if needed)
2. Runs XGBoost portfolio selection
3. Runs LSTM predictions for today
4. Exports JSONs to `public/` folder

**Wait for:** "REAL-TIME PREDICTIONS COMPLETE!"

### Step 3: Start Frontend
```powershell
npm run dev
```

**Wait for:** "Ready on http://localhost:3000"

### Step 4: Open Browser
Navigate to: **http://localhost:3000/dashboard/analytics**

---

## 📋 Detailed Step-by-Step

### PREPARATION (Before Presentation)

#### 1. Verify Dependencies
```powershell
python -c "import pandas, numpy, torch, xgboost, sklearn, ta, yfinance; print('All dependencies OK')"
```

#### 2. Run Full Pipeline
```powershell
python run_realtime_predictions.py
```

**Expected Output:**
```
================================================================================
REAL-TIME STOCK PREDICTIONS
================================================================================
Current date: 2026-02-04

[1/4] Updating stock data with latest prices...
[OK] Data ready: 124,800 rows

[2/4] Running XGBoost portfolio selection...
[OK] XGBoost completed successfully

[3/4] Running LSTM predictions for today...
[OK] LSTM predictions completed

[4/4] Exporting JSON files for frontend...
[OK] JSON export completed

================================================================================
REAL-TIME PREDICTIONS COMPLETE!
================================================================================
```

#### 3. Verify Files Created
```powershell
python test_fixes.py
```

**Check for:**
- ✅ `public/lstm_preds.json` - LSTM predictions
- ✅ `public/portfolio_vs_qqq.json` - Portfolio graph data
- ✅ `public/portfolio.json` - XGBoost portfolio

---

### DURING PRESENTATION

#### Step 1: Start Frontend Server
```powershell
npm run dev
```

**Keep this terminal open!**

#### Step 2: Open Browser
- Go to: **http://localhost:3000**
- Login (if required)
- Navigate to Dashboard

#### Step 3: Show Analytics Page
**URL:** `http://localhost:3000/dashboard/analytics`

**What to Show:**
1. **Portfolio vs QQQ Graph**
   - Point out: "This shows our XGBoost portfolio performance vs NASDAQ"
   - Hover over graph to show values
   - Note: Dates show 2026-02-04 (current date, not 2025)

2. **Key Metrics**
   - Win Rate
   - Sharpe Ratio
   - Total Trades
   - Max Drawdown

#### Step 4: Show Trading Page
**URL:** `http://localhost:3000/dashboard/trading`

**What to Show:**
1. **Select a Stock** (e.g., AAPL)
2. **LSTM Price Prediction Panel**
   - Shows: Predicted price for today
   - Shows: Confidence score
   - Shows: Date (2026-02-04)
3. **Try Different Stocks**
   - Show predictions change
   - Show different confidence scores

#### Step 5: Show Models Page
**URL:** `http://localhost:3000/dashboard/models`

**What to Show:**
1. **XGBoost Portfolio Table**
   - Top stocks selected by ML
   - ML probabilities
   - Technical indicators
2. **LSTM Controls** (if available)
   - Show model parameters
   - Explain training process

---

## 🔧 Troubleshooting During Presentation

### Problem: Graph is Empty
**Quick Fix:**
```powershell
python export_jsons.py
```
Then refresh browser (Ctrl+Shift+R)

### Problem: LSTM Predictions Not Showing
**Quick Fix:**
```powershell
python predict_today.py
python export_jsons.py
```
Then refresh browser

### Problem: Wrong Dates Showing
**Quick Fix:**
```powershell
python run_realtime_predictions.py
```
This will regenerate everything with current date

### Problem: Frontend Not Loading
**Check:**
1. Is `npm run dev` running?
2. Check terminal for errors
3. Try: `npm install` then `npm run dev`

---

## 📊 What Each Page Shows

### Analytics Page (`/dashboard/analytics`)
- ✅ Portfolio vs QQQ performance graph
- ✅ Unsupervised strategy vs SPY (if available)
- ✅ Key performance metrics
- ✅ Strategy comparison table

### Trading Page (`/dashboard/trading`)
- ✅ LSTM price predictions for selected stock
- ✅ Confidence scores
- ✅ Order placement interface
- ✅ Real-time predictions

### Models Page (`/dashboard/models`)
- ✅ XGBoost portfolio selection
- ✅ ML probabilities
- ✅ Technical indicators
- ✅ Model controls

---

## ✅ Success Checklist

Before presentation, verify:

- [ ] `python run_realtime_predictions.py` completed successfully
- [ ] `public/lstm_preds.json` exists and has data
- [ ] `public/portfolio_vs_qqq.json` exists and has data
- [ ] `public/portfolio.json` exists and has data
- [ ] Frontend starts without errors (`npm run dev`)
- [ ] Analytics page shows graph
- [ ] Trading page shows LSTM predictions
- [ ] All dates show 2026-02-04 (current date)

---

## 🎯 Presentation Flow

1. **Introduction** (30 seconds)
   - "This is an AI/ML-powered algorithmic trading system"
   - "Uses LSTM for price prediction and XGBoost for portfolio selection"

2. **Analytics Page** (1 minute)
   - Show portfolio vs QQQ graph
   - Explain outperformance
   - Show metrics

3. **Trading Page** (1 minute)
   - Select stock
   - Show LSTM prediction
   - Explain confidence score
   - Try different stocks

4. **Models Page** (1 minute)
   - Show XGBoost portfolio
   - Explain ML probabilities
   - Show technical indicators

5. **Q&A** (remaining time)

---

## 💡 Pro Tips

1. **Have Backup:**
   - Screenshots of working pages
   - Pre-generated JSON files
   - Static data ready

2. **Keep Terminal Open:**
   - Can quickly run fixes
   - See any errors immediately

3. **Browser Console:**
   - Press F12 to open
   - Check for errors
   - Verify API calls

4. **Refresh Strategy:**
   - Hard refresh: Ctrl+Shift+R
   - Clears cache
   - Gets latest data

---

## 🚨 Emergency Fixes

If everything breaks:

1. **Stop frontend** (Ctrl+C)
2. **Run:**
   ```powershell
   python run_realtime_predictions.py
   python export_jsons.py
   ```
3. **Restart frontend:**
   ```powershell
   npm run dev
   ```
4. **Hard refresh browser:** Ctrl+Shift+R

---

## 📝 Quick Command Reference

```powershell
# Full pipeline
python run_realtime_predictions.py

# Individual steps
python xgboost_portfolio.py --top_k 20
python predict_today.py
python compare_vs_nasdaq.py
python export_jsons.py

# Test everything
python test_fixes.py

# Start frontend
npm run dev
```

---

## 🎉 You're Ready!

Follow these steps and your presentation will go smoothly. All the fixes are in place:
- ✅ Real-time dates (2026-02-04)
- ✅ LSTM predictions working
- ✅ Portfolio graph fixed
- ✅ Frontend integration complete

**Good luck with your presentation!** 🚀

