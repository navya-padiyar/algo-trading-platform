# 🎯 START HERE - Presentation Execution Guide

## ⚡ QUICK START (3 Commands)

### 1️⃣ Install Dependencies (One Time)
```powershell
pip install lxml yfinance
```
**OR run:** `INSTALL_ALL_DEPS.bat`

### 2️⃣ Run Predictions
```powershell
python run_realtime_predictions.py
```
**Wait for:** "REAL-TIME PREDICTIONS COMPLETE!"

### 3️⃣ Start Frontend
```powershell
npm run dev
```
**Then open:** http://localhost:3000/dashboard/analytics

---

## 📋 DETAILED STEPS

### STEP 1: Install Missing Packages
```powershell
pip install lxml yfinance
```

**Check if installed:**
```powershell
python -c "import lxml, yfinance; print('OK')"
```

### STEP 2: Run Real-Time Predictions
```powershell
python run_realtime_predictions.py
```

**What it does:**
- ✅ Updates/loads stock data
- ✅ Runs XGBoost portfolio selection
- ✅ Runs LSTM predictions for today (2026-02-04)
- ✅ Exports JSONs to `public/` folder

**Expected output:**
```
[1/4] Updating stock data...
[OK] Data ready: 124,800 rows

[2/4] Running XGBoost...
[OK] XGBoost completed

[3/4] Running LSTM...
[OK] LSTM predictions completed

[4/4] Exporting JSONs...
[OK] JSON export completed

REAL-TIME PREDICTIONS COMPLETE!
```

**Time:** 5-15 minutes

### STEP 3: Verify Files Created
```powershell
python test_fixes.py
```

**Should show:**
- ✅ `public/lstm_preds.json` exists
- ✅ `public/portfolio_vs_qqq.json` exists
- ✅ `public/portfolio.json` exists
- ✅ No future dates

### STEP 4: Start Frontend
```powershell
npm run dev
```

**Wait for:**
```
✓ Ready in 2.5s
○ Local: http://localhost:3000
```

### STEP 5: Open Browser
1. Go to: **http://localhost:3000**
2. Login (if required)
3. Navigate to **Dashboard**

---

## 🎤 PRESENTATION FLOW

### Page 1: Analytics (`/dashboard/analytics`)
**Show:**
- Portfolio vs QQQ graph
- Point out: "Real-time predictions, current date 2026-02-04"
- Hover over graph to show values
- Explain: "XGBoost portfolio vs NASDAQ benchmark"

### Page 2: Trading (`/dashboard/trading`)
**Show:**
1. Select stock (e.g., AAPL)
2. LSTM Prediction panel shows:
   - Predicted price: $XXX.XX
   - Confidence: XX%
   - Date: 2026-02-04
3. Try different stocks
4. Show predictions change

### Page 3: Models (`/dashboard/models`)
**Show:**
- XGBoost Portfolio table
- ML probabilities
- Technical indicators
- Explain: "AI-selected portfolio"

---

## 🔧 IF SOMETHING BREAKS

### Graph Empty?
```powershell
python export_jsons.py
```
Then refresh browser (Ctrl+Shift+R)

### No LSTM Predictions?
```powershell
python predict_today.py
python export_jsons.py
```
Then refresh browser

### Wrong Dates?
```powershell
python run_realtime_predictions.py
```
This regenerates everything

---

## ✅ CHECKLIST

Before presentation:
- [ ] Dependencies installed (`lxml`, `yfinance`)
- [ ] `python run_realtime_predictions.py` completed
- [ ] `public/lstm_preds.json` exists
- [ ] `public/portfolio_vs_qqq.json` exists
- [ ] `npm run dev` running
- [ ] Browser shows graphs
- [ ] Dates show 2026-02-04 (not 2025)

---

## 📝 COMMAND REFERENCE

```powershell
# Full pipeline
python run_realtime_predictions.py

# Individual steps
python xgboost_portfolio.py --top_k 20
python predict_today.py
python compare_vs_nasdaq.py
python export_jsons.py

# Test
python test_fixes.py

# Frontend
npm run dev
```

---

## 🎉 YOU'RE READY!

Follow these 3 steps:
1. Install deps
2. Run predictions
3. Start frontend

**Everything will work in the frontend!** 🚀

