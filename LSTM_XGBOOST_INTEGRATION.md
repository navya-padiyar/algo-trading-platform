# 🔗 LSTM + XGBoost Integration Guide

**How LSTM predictions are generated ONLY for XGBoost-selected stocks**

---

## 🎯 Integration Flow

```
┌─────────────────────┐
│  XGBoost Pipeline   │
│  (Portfolio Selection)│
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  portfolio.json     │
│  (Top-K stocks)        │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  LSTM Notebook      │
│  (Loads portfolio)  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Downloads data     │
│  ONLY for portfolio │
│  stocks             │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Trains LSTM        │
│  for each stock     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  lstm_preds.csv     │
│  (Predictions for   │
│   portfolio only)   │
└─────────────────────┘
```

---

## ✅ How It Works

### **Step 1: XGBoost Selects Portfolio**

```powershell
py xgboost_portfolio.py --top_k 20
```

**Output:**
- Selects top 20 stocks based on ML predictions
- Saves to `signals_for_tradingview.csv`
- Exports to `public/portfolio.json`

**Example portfolio:**
```json
[
  {"ticker": "AAPL", "ml_prob": 0.85, "close": 150.25},
  {"ticker": "MSFT", "ml_prob": 0.82, "close": 380.50},
  {"ticker": "GOOGL", "ml_prob": 0.80, "close": 140.30},
  ...
]
```

---

### **Step 2: LSTM Loads Portfolio**

In `AlgoTrading_Project_lstm_pytorch.ipynb` (Cell 3):

```python
# Load XGBoost portfolio tickers
portfolio_tickers = load_portfolio_tickers()
# Returns: ['AAPL', 'MSFT', 'GOOGL', ...] (20 stocks)
```

**What happens:**
- Reads `public/portfolio.json`
- Extracts ticker symbols
- **Only these tickers will be used for LSTM**

---

### **Step 3: LSTM Downloads Data for Portfolio Only**

In Cell 4:

```python
# Download data ONLY for portfolio tickers
for ticker in portfolio_tickers:  # ['AAPL', 'MSFT', ...]
    ticker_data = yf.download(ticker, ...)
    # Only downloads for XGBoost-selected stocks
```

**Result:**
- Downloads data for 20 stocks (not all S&P 500)
- Filters to ensure only portfolio stocks
- Verifies tickers match

---

### **Step 4: LSTM Trains for Each Portfolio Stock**

In Cell 5:

```python
# Train LSTM for each XGBoost portfolio stock
for ticker in df_train['ticker'].unique():  # Only portfolio tickers
    model = train_lstm_pytorch(df_ticker, ...)
    # Generates predictions for this stock
```

**Result:**
- One LSTM model per portfolio stock
- Predictions only for XGBoost-selected stocks
- No predictions for other stocks

---

### **Step 5: Export Predictions**

```python
# Export to CSV
lstm_preds_df.to_csv('lstm_preds.csv')
```

**Output format:**
```csv
date,ticker,prediction,confidence
2025-01-15,AAPL,155.30,0.8
2025-01-15,MSFT,385.20,0.8
2025-01-15,GOOGL,142.50,0.8
...
```

**Important:** Only contains predictions for XGBoost portfolio stocks!

---

## 🔍 Verification

### **Check 1: Portfolio Tickers**

```python
# In notebook, Cell 3 output should show:
✓ Loaded 20 tickers from XGBoost portfolio: ['AAPL', 'MSFT', ...]
✓ LSTM will predict prices for 20 XGBoost-selected stocks
```

### **Check 2: Data Download**

```python
# In notebook, Cell 4 output should show:
✓ Verified: LSTM will predict for 20 stocks
  Stocks: ['AAPL', 'MSFT', 'GOOGL', ...]
```

### **Check 3: Training Summary**

```python
# In notebook, Cell 5 output should show:
✓ Successfully trained for 20 stocks: ['AAPL', 'MSFT', ...]
✓ Predictions for 20 XGBoost portfolio stocks
```

### **Check 4: CSV File**

```powershell
# Verify predictions only for portfolio stocks
py -c "import pandas as pd; df = pd.read_csv('lstm_preds.csv'); print('Tickers:', sorted(df['ticker'].unique().tolist())); print('Count:', len(df['ticker'].unique()))"
```

**Expected:** Should match XGBoost portfolio tickers!

---

## 📊 Complete Workflow

### **1. Run XGBoost (Select Portfolio)**

```powershell
py xgboost_portfolio.py --top_k 20
py export_jsons.py
```

**Result:** `public/portfolio.json` with 20 stocks

---

### **2. Run LSTM (Predict for Portfolio Only)**

```powershell
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace
```

**What happens:**
1. Loads 20 tickers from `public/portfolio.json`
2. Downloads data for those 20 stocks only
3. Trains LSTM for each of the 20 stocks
4. Generates predictions for those 20 stocks only
5. Saves to `lstm_preds.csv`

---

### **3. Export for Frontend**

```powershell
py export_jsons.py
```

**Result:** `public/lstm_preds.json` with predictions for portfolio stocks

---

### **4. View in Frontend**

**Trading Page:** `http://localhost:3000/dashboard/trading`

- Select any stock from XGBoost portfolio
- LSTM prediction appears automatically
- **Only portfolio stocks have predictions!**

---

## ✅ Key Points

1. **LSTM ONLY predicts for XGBoost-selected stocks**
   - No predictions for other stocks
   - Portfolio stocks are loaded from `public/portfolio.json`

2. **Data is filtered at multiple stages:**
   - Cell 3: Load portfolio tickers
   - Cell 4: Download data only for portfolio
   - Cell 5: Train only for portfolio stocks

3. **Verification is built-in:**
   - Notebook prints which stocks are being processed
   - Summary shows successful/failed stocks
   - CSV contains only portfolio tickers

4. **Frontend integration:**
   - Trading page shows predictions for selected stock
   - Only works for stocks in XGBoost portfolio
   - Other stocks won't have predictions

---

## 🎓 For Presentation

**Say:**
> "Our LSTM model only generates price predictions for the stocks that XGBoost selected for our portfolio. This ensures we're focusing our predictions on the stocks our ML model has already identified as promising."

**Show:**
1. XGBoost portfolio table (20 stocks)
2. LSTM predictions CSV (same 20 stocks)
3. Trading page (select portfolio stock → see prediction)

---

## 🔧 Troubleshooting

### **Issue: LSTM predicting for all stocks, not just portfolio**

**Check:**
1. Is `public/portfolio.json` present?
2. Does Cell 3 show correct ticker count?
3. Does Cell 4 verify tickers match?

**Fix:**
```powershell
# Re-run XGBoost and export
py xgboost_portfolio.py --top_k 20
py export_jsons.py

# Then re-run LSTM notebook
```

### **Issue: Some portfolio stocks missing predictions**

**Possible causes:**
- Insufficient data for that stock
- Date range issues
- Download errors

**Check notebook output:**
- Look for "Failed for X stocks" message
- Check which stocks failed
- Verify data availability for those stocks

---

## 📝 Summary

✅ **LSTM is integrated with XGBoost portfolio selection**

✅ **LSTM ONLY predicts for XGBoost-selected stocks**

✅ **Verification is built into the notebook**

✅ **Frontend shows predictions for portfolio stocks only**

**Everything is connected and working correctly!** 🚀





