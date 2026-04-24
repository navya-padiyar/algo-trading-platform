# LSTM Integration Guide

This guide explains how to use the updated LSTM notebook with:
- ✅ Flexible date ranges (train till 2024, predict 2025)
- ✅ XGBoost portfolio filtering (only predict stocks chosen by XGBoost)
- ✅ Export for frontend visualization

---

## 📋 Prerequisites

1. **Run XGBoost pipeline first** to generate portfolio:
   ```powershell
   py xgboost_portfolio.py --top_k 20
   py export_jsons.py
   ```
   This creates `public/portfolio.json` with the selected tickers.

2. **Install required packages** (if not already installed):
   ```powershell
   pip install pandas yfinance numpy tensorflow scikit-learn
   ```

---

## 🔧 Step-by-Step Usage

### Step 1: Open the LSTM Notebook

Open `AlgoTrading_Project_lstm.ipynb` in Jupyter/Colab.

### Step 2: Configure Date Ranges

In **Cell 2** (Data Collection), you'll see:

```python
train_end_date = pd.Timestamp("2024-12-31")  # Train on data up to this date
test_end_date = pd.Timestamp("2025-12-31")   # Predict for this period
```

**Modify these dates** as needed:
- `train_end_date`: Last date to use for training
- `test_end_date`: Last date to predict (or `None` for open-ended)

### Step 3: Run the Updated Cells

The notebook has been updated to:

1. **Automatically load XGBoost portfolio tickers** from `public/portfolio.json`
2. **Download data for all portfolio stocks** using `yfinance`
3. **Filter to only portfolio tickers**
4. **Split data by date** (not just percentage)

### Step 4: Train Your LSTM Model

Continue with your existing LSTM training code. The notebook will:
- Use `df_train` for training
- Use `df_test` for predictions

### Step 5: Export Predictions

After generating `test_predict`, run the **export cell** (newly added). It will:
- Match predictions to dates and tickers
- Export to `lstm_preds.csv`
- Format: `date, ticker, prediction, confidence`

### Step 6: Convert to JSON for Frontend

```powershell
py export_jsons.py
```

This creates `public/lstm_preds.json` ready for the frontend.

---

## 📁 File Structure

```
AlgoTrading_Project/
├── lstm_helper.py              # Helper functions (load portfolio, export)
├── AlgoTrading_Project_lstm.ipynb  # Updated LSTM notebook
├── lstm_preds.csv              # Generated predictions (CSV)
├── public/
│   └── lstm_preds.json         # Frontend-ready JSON
└── public/
    └── portfolio.json          # XGBoost portfolio (from xgboost_portfolio.py)
```

---

## 🔍 How It Works

### 1. Portfolio Loading
```python
portfolio_tickers = load_portfolio_tickers()
# Returns: ['AAPL', 'MSFT', 'GOOGL', ...] from public/portfolio.json
```

### 2. Data Filtering
```python
df = filter_to_portfolio(df, portfolio_tickers)
# Only keeps rows where ticker is in XGBoost portfolio
```

### 3. Date-Based Splitting
```python
df_train = df[df["date"] <= train_end_date]  # Train: up to 2024-12-31
df_test = df[(df["date"] > train_end_date) & (df["date"] <= test_end_date)]  # Test: 2025
```

### 4. Export
```python
export_lstm_predictions(
    pred_dates=test_dates,
    pred_tickers=test_tickers,
    pred_prices=pred_prices
)
```

---

## ⚠️ Important Notes

1. **Single vs Multi-Ticker**: The original notebook was for one stock (AAPL). The updated version supports multiple tickers, but you may need to:
   - Train separate models per ticker, OR
   - Modify your LSTM to handle multi-ticker sequences

2. **Data Structure**: Make sure your `df_test` has `date` and `ticker` columns matching the predictions.

3. **Prediction Alignment**: The export cell assumes `test_predict` aligns with `df_test` rows. Adjust if your structure differs.

---

## 🐛 Troubleshooting

### "No portfolio tickers found"
- Run XGBoost pipeline first: `py xgboost_portfolio.py --top_k 20`
- Then: `py export_jsons.py`

### "df_test not found"
- Make sure you've run the data collection and splitting cells
- Check that `train_end_date` and `test_end_date` are set correctly

### Predictions don't match dates
- Verify `test_predict` length matches `df_test` length
- Adjust the export cell to match your actual data structure

---

## 🎯 Next Steps

After exporting:
1. ✅ Run `py export_jsons.py`
2. ✅ Start frontend: `npm run dev`
3. ✅ View LSTM predictions on Trading/Models page

---

## 📝 Example Workflow

```powershell
# 1. Generate XGBoost portfolio
py xgboost_portfolio.py --top_k 20
py export_jsons.py

# 2. Run LSTM notebook (in Jupyter/Colab)
#    - Modify train_end_date, test_end_date
#    - Run all cells
#    - Export predictions

# 3. Convert to JSON
py export_jsons.py

# 4. View in frontend
npm run dev
# Open: http://localhost:3000/dashboard/trading
```

---

**Questions?** Check the notebook comments or review `lstm_helper.py` for function details.


