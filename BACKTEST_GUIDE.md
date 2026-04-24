# 📊 Backtesting Guide

## How to Run Backtest

### **Quick Start:**
```
Double-click: RUN_BACKTEST.bat
```

### **Manual Steps:**
```powershell
# 1. Make sure you have signals data
python xgboost_portfolio.py --top_k 20

# 2. Run backtest
python compare_vs_nasdaq.py

# 3. Export to JSON for frontend
python export_jsons.py

# 4. View detailed output
python VIEW_BACKTEST_OUTPUT.py
```

---

## What the Backtest Does

The backtest (`compare_vs_nasdaq.py`) performs:

1. **Loads XGBoost signals** from `signals_for_tradingview.csv`
2. **Selects top 5 stocks** by ML probability
3. **Runs trading strategy**:
   - BUY when: `ml_prob > 0.55` AND `close > sma_50` AND `rsi_14` between 40-75 AND `macd_line > macd_signal`
   - Holds equal-weight portfolio
4. **Calculates equity curve** for portfolio
5. **Downloads QQQ data** (NASDAQ benchmark)
6. **Compares performance** portfolio vs QQQ
7. **Saves results** to `portfolio_vs_qqq.csv`

---

## Viewing Backtest Output

### **Option 1: Command Line Output**
```powershell
python VIEW_BACKTEST_OUTPUT.py
```

**Shows:**
- Summary statistics
- Final returns (Portfolio vs QQQ)
- Risk metrics (volatility, Sharpe ratio)
- Drawdown analysis
- Best/worst days
- Recent performance

### **Option 2: Frontend Graph**
1. Run backtest: `RUN_BACKTEST.bat`
2. Open: http://localhost:3000/dashboard/analytics
3. See "Portfolio vs NASDAQ (QQQ)" graph

### **Option 3: CSV File**
Open `portfolio_vs_qqq.csv` in Excel or any spreadsheet:
- `date`: Trading date
- `portfolio_eq`: Portfolio equity (cumulative)
- `qqq_eq`: QQQ benchmark equity (cumulative)

---

## Fixing "Portfolio vs QQQ Graph Not Working"

### **Issue: Graph shows "No portfolio data found"**

**Solution:**
1. **Run backtest:**
   ```powershell
   python compare_vs_nasdaq.py
   python export_jsons.py
   ```

2. **Check files exist:**
   - `portfolio_vs_qqq.csv` (in project root)
   - `public/portfolio_vs_qqq.json` (in public folder)

3. **Verify JSON format:**
   ```powershell
   # Check if file exists and has data
   python -c "import json; data=json.load(open('public/portfolio_vs_qqq.json')); print(f'Records: {len(data)}'); print(data[0] if data else 'Empty')"
   ```

4. **Refresh Analytics page:**
   - Open: http://localhost:3000/dashboard/analytics
   - Press F5 to refresh
   - Check browser console (F12) for errors

---

## Backtest Output Example

```
======================================================================
BACKTEST OUTPUT: Portfolio vs QQQ Benchmark
======================================================================

📊 SUMMARY STATISTICS
----------------------------------------------------------------------
Date Range:     2020-01-01 to 2024-12-31
Total Days:     1250
Trading Days:   1250

💰 FINAL PERFORMANCE
----------------------------------------------------------------------
Portfolio Equity:  1.4523 (+45.23%)
QQQ Equity:        1.3821 (+38.21%)
Outperformance:     +7.02%

📈 RISK METRICS
----------------------------------------------------------------------
Portfolio Volatility:  18.45% (annualized)
QQQ Volatility:        16.32% (annualized)
Portfolio Sharpe:      2.45
QQQ Sharpe:            2.34

📉 DRAWDOWN
----------------------------------------------------------------------
Max Drawdown (Portfolio):  -12.45%
Max Drawdown (QQQ):        -15.23%
```

---

## Troubleshooting

### **Error: "signals_for_tradingview.csv not found"**
```powershell
# Generate signals first
python xgboost_portfolio.py --top_k 20
```

### **Error: "QQQ download failed"**
- Check internet connection
- yfinance might be rate-limited, wait a few minutes

### **Graph still not showing:**
1. Check browser console (F12) for errors
2. Verify `public/portfolio_vs_qqq.json` exists
3. Check JSON format is correct (should have `date`, `portfolio_eq`, `qqq_eq`)
4. Clear browser cache and refresh

### **Data format issues:**
```powershell
# Re-export with correct format
python export_jsons.py
```

---

## Files Generated

After running backtest:

- `portfolio_vs_qqq.csv` - Raw backtest data (CSV)
- `public/portfolio_vs_qqq.json` - Frontend data (JSON)
- Console output - Detailed statistics

---

**Run `RUN_BACKTEST.bat` to execute backtest and view results!** 🚀



