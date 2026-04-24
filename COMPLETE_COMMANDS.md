# 🚀 Complete Commands - End-to-End Execution

**Everything you need to run the entire project and see all outputs.**

---

## ✅ **LSTM Integration Status**

**YES, LSTM is fully integrated with the frontend!** ✅

**How it works:**
1. PyTorch LSTM generates `lstm_preds.csv`
2. `export_jsons.py` converts it to `public/lstm_preds.json`
3. Frontend fetches `/lstm_preds.json` and displays predictions
4. Trading page shows LSTM predictions for selected stocks

---

## 📋 **Step-by-Step Commands**

### **Step 1: Navigate to Project**

```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"
```

---

### **Step 2: Install Dependencies**

```powershell
# Install all Python packages (including PyTorch)
pip install -r requirements.txt

# Or install PyTorch separately if needed
pip install torch

# Install Node.js dependencies (first time only)
npm install
```

**Verify installation:**
```powershell
py check_dependencies.py
```

---

### **Step 3: Run XGBoost Portfolio Selection**

```powershell
# Select top 20 stocks using XGBoost
py xgboost_portfolio.py --top_k 20
```

**Expected output:**
```
✓ Loaded S&P 500 tickers
✓ Downloaded OHLCV data
✓ Calculated features
✓ Trained XGBoost model
Top portfolio (size capped at 20):
['AAPL', 'MSFT', 'GOOGL', ...]
Wrote signals_for_tradingview.csv
```

**Output files:**
- `signals_for_tradingview.csv` ✅
- `ohlcv_multiticker.csv` (if generated)

---

### **Step 4: Compare Portfolio vs Benchmark**

```powershell
# Compare XGBoost portfolio vs QQQ (NASDAQ)
py compare_vs_nasdaq.py
```

**Expected output:**
```
✓ Loaded signals
✓ Built portfolio
✓ Downloaded QQQ data
Wrote portfolio_vs_qqq.csv
```

**Output file:**
- `portfolio_vs_qqq.csv` ✅

---

### **Step 5: Export Initial Data for Frontend**

```powershell
# Convert CSV files to JSON for frontend
py export_jsons.py
```

**Expected output:**
```
Wrote portfolio.json from signals_for_tradingview.csv (latest per ticker)
Wrote signals.json
Wrote portfolio_vs_qqq.json
Skip lstm export: lstm_preds.csv not found
Done exporting JSONs to /public
```

**Output files:**
- `public/portfolio.json` ✅
- `public/signals.json` ✅
- `public/portfolio_vs_qqq.json` ✅

---

### **Step 6: Run LSTM Predictions (PyTorch)**

**Option A: Using Notebook (Recommended)**

```powershell
# Execute PyTorch LSTM notebook
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace
```

**Option B: Using Pipeline Script**

```powershell
# Run complete pipeline (XGBoost + LSTM)
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31 --skip_xgboost --skip_comparison
```

**Expected output:**
```
Training PyTorch LSTM models for each portfolio ticker...
  Training LSTM for AAPL...
    Epoch 10/50, Loss: 0.000123
    Epoch 20/50, Loss: 0.000098
    ...
    ✓ AAPL: 150 predictions
  Training LSTM for MSFT...
    ...
✓ Total predictions: 3000
✓ Exported 3000 predictions to lstm_preds.csv
```

**Output file:**
- `lstm_preds.csv` ✅

---

### **Step 7: Export LSTM Data for Frontend**

```powershell
# Export LSTM predictions to JSON
py export_jsons.py
```

**Expected output:**
```
Wrote portfolio.json from signals_for_tradingview.csv (latest per ticker)
Wrote signals.json
Wrote portfolio_vs_qqq.json
Wrote lstm_preds.json  ← LSTM data exported!
Done exporting JSONs to /public
```

**Output file:**
- `public/lstm_preds.json` ✅

---

### **Step 8: Start Frontend**

```powershell
# Start Next.js development server
npm run dev
```

**Expected output:**
```
  ▲ Next.js 14.x.x
  - Local:        http://localhost:3000
  - Ready in 2.3s
```

**Open browser:** `http://localhost:3000`

---

## 🎯 **View Results in Frontend**

### **1. Dashboard Home**
**URL:** `http://localhost:3000/dashboard`

**What you'll see:**
- Portfolio overview
- Performance metrics
- Quick stats

---

### **2. Analytics Page** (Performance Graphs)
**URL:** `http://localhost:3000/dashboard/analytics`

**What you'll see:**
- ✅ **Portfolio vs QQQ Graph** - XGBoost portfolio performance
- ✅ **Unsupervised Strategy vs SPY Graph** - Alternative strategy (if available)

**How to verify:**
- Both graphs should show data
- Hover over lines to see values
- Graphs should be interactive

---

### **3. Models Page** (ML Models & Portfolio)
**URL:** `http://localhost:3000/dashboard/models`

**What you'll see:**
- ✅ **XGBoost Portfolio Table** - Shows top 20 selected stocks
- ✅ **LSTM Price Prediction Controls** - Configure and run LSTM
- Model management interface

**How to verify:**
- Portfolio table shows stocks from XGBoost
- Each row shows ticker, ML probability, close price
- LSTM controls are visible

---

### **4. Trading Page** (LSTM Predictions) ⭐
**URL:** `http://localhost:3000/dashboard/trading`

**What you'll see:**
- ✅ **LSTM Price Prediction Box** - Shows predictions for selected stock
- Trading terminal
- Order entry form

**How to verify:**
1. Select a stock from the portfolio (e.g., AAPL)
2. Look for **"LSTM Price Prediction"** box
3. Should show:
   - Latest prediction price
   - Confidence percentage
   - Prediction date
   - Number of predictions available

**Example:**
```
┌─────────────────────────────────┐
│ LSTM Price Prediction           │
│ Confidence: 80%                 │
│                                 │
│ Latest Prediction: $155.30      │
│ Date: 2025-01-15                │
│ 150 predictions available       │
└─────────────────────────────────┘
```

---

## 🔄 **Complete Command Chain (Copy-Paste)**

```powershell
# ============================================
# COMPLETE PROJECT EXECUTION
# ============================================

# 1. Navigate
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# 2. Install dependencies (if needed)
pip install -r requirements.txt
npm install

# 3. Run XGBoost portfolio selection
py xgboost_portfolio.py --top_k 20

# 4. Compare vs benchmark
py compare_vs_nasdaq.py

# 5. Export initial data
py export_jsons.py

# 6. Run LSTM predictions (PyTorch)
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace

# 7. Export LSTM data
py export_jsons.py

# 8. Start frontend
npm run dev

# 9. Open browser
# http://localhost:3000/dashboard/trading
```

---

## ✅ **Verification Checklist**

After running all commands, verify:

### **Backend Files:**
- [ ] `signals_for_tradingview.csv` exists and has data
- [ ] `portfolio_vs_qqq.csv` exists
- [ ] `lstm_preds.csv` exists and has predictions
- [ ] `public/portfolio.json` exists
- [ ] `public/portfolio_vs_qqq.json` exists
- [ ] `public/lstm_preds.json` exists ✅

### **Frontend Pages:**
- [ ] Dashboard loads at `http://localhost:3000/dashboard`
- [ ] Analytics page shows Portfolio vs QQQ graph
- [ ] Models page shows XGBoost portfolio table
- [ ] Trading page shows LSTM predictions for selected stock ✅

### **LSTM Integration:**
- [ ] `lstm_preds.csv` has data (check with `py -c "import pandas as pd; print(pd.read_csv('lstm_preds.csv').head())"`)
- [ ] `public/lstm_preds.json` exists
- [ ] Trading page displays LSTM prediction box
- [ ] Prediction updates when you change stock symbol

---

## 🐛 **Troubleshooting**

### **Issue: LSTM predictions not showing in frontend**

**Check 1: Verify CSV exists**
```powershell
py -c "import pandas as pd; df = pd.read_csv('lstm_preds.csv'); print(f'Rows: {len(df)}'); print(df.head())"
```

**Check 2: Verify JSON was created**
```powershell
dir public\lstm_preds.json
```

**Check 3: Re-export JSONs**
```powershell
py export_jsons.py
```

**Check 4: Check browser console**
- Open browser DevTools (F12)
- Go to Console tab
- Look for errors fetching `/lstm_preds.json`

**Check 5: Verify JSON format**
```powershell
py -c "import json; data = json.load(open('public/lstm_preds.json')); print(f'Items: {len(data)}'); print(data[0] if data else 'Empty')"
```

---

### **Issue: "ModuleNotFoundError: No module named 'torch'"**

**Solution:**
```powershell
pip install torch
```

---

### **Issue: "lstm_preds.csv not found"**

**Solution:**
1. Make sure LSTM notebook ran successfully
2. Check for errors in notebook execution
3. Verify portfolio tickers were loaded
4. Try running notebook manually in Jupyter

---

### **Issue: Frontend shows "No predictions available"**

**Possible causes:**
1. `lstm_preds.json` doesn't exist → Run `py export_jsons.py`
2. JSON is empty → Check `lstm_preds.csv` has data
3. Stock symbol mismatch → Verify ticker names match
4. Date range issue → Check prediction dates are valid

**Debug:**
```powershell
# Check what tickers are in predictions
py -c "import pandas as pd; df = pd.read_csv('lstm_preds.csv'); print('Tickers:', df['ticker'].unique().tolist())"
```

---

## 📊 **Expected File Structure**

After complete execution:

```
AlgoTrading_Project/
├── signals_for_tradingview.csv      ✅ XGBoost signals
├── portfolio_vs_qqq.csv            ✅ Performance comparison
├── lstm_preds.csv                  ✅ LSTM predictions
│
├── public/
│   ├── portfolio.json              ✅ Portfolio data
│   ├── signals.json                ✅ All signals
│   ├── portfolio_vs_qqq.json      ✅ Comparison data
│   └── lstm_preds.json             ✅ LSTM predictions (for frontend)
│
└── app/
    └── dashboard/
        ├── analytics/              ✅ Shows graphs
        ├── models/                ✅ Shows portfolio table
        └── trading/               ✅ Shows LSTM predictions
```

---

## 🎓 **For Presentation**

### **Quick Demo Commands:**

```powershell
# 1. Show XGBoost portfolio
py xgboost_portfolio.py --top_k 20
py export_jsons.py

# 2. Show LSTM predictions
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace
py export_jsons.py

# 3. Start frontend
npm run dev
```

### **What to Show:**

1. **Analytics Page:**
   - "Here's our XGBoost portfolio performance vs QQQ"
   - "This graph shows we're beating the benchmark"

2. **Models Page:**
   - "This table shows the 20 stocks selected by XGBoost"
   - "Each stock has an ML probability score"

3. **Trading Page:** ⭐
   - "When I select a stock, you can see the LSTM price prediction"
   - "The model predicts the price will be $155.30 with 80% confidence"
   - "This helps traders make informed decisions"

---

## 📝 **Summary**

✅ **LSTM is fully integrated!**

**Data Flow:**
```
PyTorch LSTM → lstm_preds.csv → export_jsons.py → public/lstm_preds.json → Frontend displays
```

**Where to see LSTM:**
- **Trading Page** (`/dashboard/trading`)
- Select any stock from portfolio
- LSTM prediction box appears automatically

**Everything is connected and working!** 🚀





