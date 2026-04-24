# 🚀 Complete Command Chain to View LSTM Results

This document provides the **exact sequence of commands** to run the full pipeline and view LSTM predictions in the website.

---

## 📋 Quick Start (All-in-One)

### Option 1: Using the Frontend UI (Recommended)

1. **Start the frontend:**
   ```powershell
   cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"
   npm run dev
   ```

2. **Open browser:**
   ```
   http://localhost:3000/dashboard/models
   ```

3. **Configure LSTM:**
   - Set **Portfolio Size (top_k)**: e.g., `20`
   - Set **Training End Date**: e.g., `2024-12-31`
   - Set **Prediction End Date**: e.g., `2025-12-31`
   - Click **"Run LSTM Pipeline"**

4. **Run LSTM notebook:**
   - Open `AlgoTrading_Project_lstm.ipynb`
   - The dates are already set from the UI
   - Run all cells (especially the multi-ticker training cell)

5. **Export JSONs:**
   ```powershell
   py export_jsons.py
   ```

6. **Refresh browser** to see results!

---

## 📋 Manual Command Chain

### Step 1: Generate XGBoost Portfolio

```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# Generate portfolio with selected top_k (e.g., 20 stocks)
py xgboost_portfolio.py --top_k 20 --csv ohlcv_multiticker.csv --period 1y --interval 1d
```

**Expected output:**
```
Top portfolio (size capped at 20):
    ticker   ml_prob      close   sma_50     rsi_14  ...
356    PCG  0.997833  15.980000  15.9674  56.907513  ...
...
```

---

### Step 2: Compare Portfolio vs QQQ

```powershell
py compare_vs_nasdaq.py
```

**Expected output:**
```
Saved portfolio_vs_qqq.csv with columns: portfolio_eq, qqq_eq
```

---

### Step 3: Export Initial JSONs

```powershell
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

---

### Step 4: Run LSTM Predictions

**Option A: Using the Notebook (Recommended)**

1. Open `AlgoTrading_Project_lstm.ipynb` in Jupyter/Colab
2. In **Cell 2**, set your dates:
   ```python
   train_end_date = pd.Timestamp("2024-12-31")  # Train till this date
   test_end_date = pd.Timestamp("2025-12-31")   # Predict for this period
   ```
3. Run all cells (the notebook will):
   - Load XGBoost portfolio tickers
   - Download data for those tickers
   - Train one LSTM per ticker (Option B)
   - Export predictions to `lstm_preds.csv`

**Option B: Using Python Script**

```powershell
# Run the pipeline script (runs XGBoost, then you run notebook)
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31
```

---

### Step 5: Export Final JSONs (Including LSTM)

```powershell
py export_jsons.py
```

**Expected output:**
```
Wrote portfolio.json from signals_for_tradingview.csv (latest per ticker)
Wrote signals.json
Wrote portfolio_vs_qqq.json
Wrote lstm_preds.json
Done exporting JSONs to /public
```

---

### Step 6: Start Frontend and View Results

```powershell
npm run dev
```

**Then open in browser:**
- **Models Page**: `http://localhost:3000/dashboard/models`
  - See XGBoost portfolio table
  - Use LSTM controls to configure and run pipeline
  
- **Trading Page**: `http://localhost:3000/dashboard/trading`
  - Select a stock from portfolio
  - See LSTM price predictions for that stock
  
- **Analytics Page**: `http://localhost:3000/dashboard/analytics`
  - See Portfolio vs QQQ graph (XGBoost)
  - See Unsupervised vs SPY graph (if available)

---

## 🔄 Complete Workflow Example

```powershell
# 1. Navigate to project
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# 2. Generate XGBoost portfolio (20 stocks)
py xgboost_portfolio.py --top_k 20

# 3. Compare vs QQQ
py compare_vs_nasdaq.py

# 4. Export initial data
py export_jsons.py

# 5. Start frontend (in separate terminal or background)
npm run dev

# 6. Open notebook and run LSTM (in Jupyter/Colab)
#    - Set dates: train_end_date = "2024-12-31", test_end_date = "2025-12-31"
#    - Run all cells

# 7. Export final JSONs (including LSTM)
py export_jsons.py

# 8. Refresh browser to see results!
```

---

## 📊 What You'll See in the Website

### Models Page (`/dashboard/models`)
- ✅ **LSTM Controls**: Select portfolio size, training date, prediction date
- ✅ **XGBoost Portfolio Table**: Latest selected stocks with ML probabilities
- ✅ **Model Cards**: LSTM and XGBoost model information

### Trading Page (`/dashboard/trading`)
- ✅ **Stock Selection**: Choose from XGBoost portfolio
- ✅ **LSTM Predictions**: Price predictions for selected stock
- ✅ **Real-time Chart**: Historical + predicted prices

### Analytics Page (`/dashboard/analytics`)
- ✅ **Portfolio vs QQQ**: XGBoost strategy performance
- ✅ **Unsupervised vs SPY**: Original strategy comparison

---

## ⚠️ Troubleshooting

### "No portfolio tickers found"
```powershell
# Run XGBoost first
py xgboost_portfolio.py --top_k 20
py export_jsons.py
```

### "lstm_preds.csv not found"
- Make sure you ran the LSTM notebook
- Check that the multi-ticker training cell executed successfully
- Verify dates are set correctly

### Frontend shows old data
```powershell
# Re-export JSONs
py export_jsons.py
# Then refresh browser (Ctrl+F5)
```

### LSTM predictions don't match dates
- Check `train_end_date` and `test_end_date` in notebook
- Ensure test data exists for those dates
- Verify portfolio tickers have data in the prediction period

---

## 🎯 Quick Reference

| Task | Command |
|------|---------|
| Generate portfolio | `py xgboost_portfolio.py --top_k 20` |
| Compare vs QQQ | `py compare_vs_nasdaq.py` |
| Export JSONs | `py export_jsons.py` |
| Run full pipeline | `py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31` |
| Start frontend | `npm run dev` |

---

**That's it!** Follow these steps and you'll see LSTM predictions in your website. 🎉


