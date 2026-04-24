# 📊 Commands to See Today's Predictions for Top Portfolio

## Quick Start (Recommended)

### Option 1: Run Predict Today Script (Fastest)
```powershell
# Generate today's predictions for all stocks
python predict_today.py
```

This will:
- ✅ Load historical data from `ohlcv_multiticker.csv`
- ✅ Generate LSTM predictions for today's closing price
- ✅ Show top 10 predictions sorted by expected price change
- ✅ Save results to `predictions_today_YYYYMMDD.csv`

**Output:** Console shows predictions with:
- Predicted Price (LSTM)
- Actual Price (latest available)
- Predicted Change %
- XGBoost Buy Signal Probability

---

## Option 2: Full Pipeline (Complete Predictions)

### Step 1: Get Top Portfolio (XGBoost)
```powershell
# Select top 20 stocks for portfolio
python xgboost_portfolio.py --top_k 20
```

**Output:** Creates `signals_for_tradingview.csv` with top stocks

### Step 2: Generate Today's Predictions
```powershell
# Generate predictions for today
python predict_today.py
```

**Output:** `predictions_today_YYYYMMDD.csv` with today's predictions

### Step 3: View Results
```powershell
# View the predictions file
python -c "import pandas as pd; df = pd.read_csv('predictions_today_$(Get-Date -Format 'yyyyMMdd').csv'); print(df[['ticker', 'predicted_price', 'actual_price', 'prediction_change_pct']].head(20))"
```

---

## Option 3: Via Backend API (If Backend is Running)

### Start Backend First
```powershell
cd backend
uvicorn main:app --reload --port 8000
```

### Get Top Portfolio
```powershell
# Get top 20 portfolio stocks
curl http://localhost:8000/api/models/portfolio?top_k=20
```

### Get Today's LSTM Predictions
```powershell
# Get all LSTM predictions
curl http://localhost:8000/api/lstm/predictions

# Get predictions for specific ticker
curl http://localhost:8000/api/lstm/predictions?ticker=AAPL
```

### Get Latest Signals (XGBoost + LSTM)
```powershell
# Get latest signals for all stocks
curl http://localhost:8000/api/signals/latest

# Get latest signal for specific ticker
curl http://localhost:8000/api/signals/latest?ticker=AAPL
```

### Get Combined Signals (Today's Date)
```powershell
# Get signals for today
$today = Get-Date -Format "yyyy-MM-dd"
curl "http://localhost:8000/api/signals/?date_from=$today&date_to=$today"
```

---

## Option 4: View in Browser (Frontend)

### Start Frontend
```powershell
npm run dev
```

### View Predictions
1. **Trading Page:** http://localhost:3000/dashboard/trading
   - Shows LSTM predictions for selected stock
   - Displays in the Order Entry panel

2. **Models Page:** http://localhost:3000/dashboard/models
   - Shows top portfolio stocks
   - Displays XGBoost buy signals

3. **Analytics Page:** http://localhost:3000/dashboard/analytics
   - Shows portfolio performance
   - Includes prediction accuracy metrics

---

## Detailed Commands

### Generate Predictions for Top Portfolio Only

```powershell
# Step 1: Get top portfolio
python xgboost_portfolio.py --top_k 20

# Step 2: Extract tickers from portfolio
python -c "import pandas as pd; df = pd.read_csv('signals_for_tradingview.csv'); tickers = df['ticker'].unique()[:20]; print(' '.join(tickers))"

# Step 3: Generate predictions (modify predict_today.py to filter by these tickers)
python predict_today.py
```

### Filter Predictions by Date

```powershell
# View predictions for today only
python -c "import pandas as pd; from datetime import datetime; df = pd.read_csv('predictions_today_$(Get-Date -Format 'yyyyMMdd').csv'); today = datetime.now().strftime('%Y-%m-%d'); print(df[df['date'] == today])"
```

### Sort by Best Predictions

```powershell
# Show top 10 by predicted price increase
python -c "import pandas as pd; df = pd.read_csv('predictions_today_$(Get-Date -Format 'yyyyMMdd').csv'); print(df.nlargest(10, 'prediction_change_pct')[['ticker', 'predicted_price', 'prediction_change_pct']])"
```

---

## Understanding the Output

### From `predict_today.py`:

```
TOP 10 PREDICTIONS (by predicted price increase):
Ticker   |    Predicted |       Actual |   Change % |   XGB Prob
AAPL     | $    175.50 |      $174.20 |     +0.75% |      65.2%
MSFT     | $    380.25 |      $378.90 |     +0.36% |      72.1%
...
```

**Columns:**
- **Ticker**: Stock symbol
- **Predicted**: LSTM predicted closing price for today
- **Actual**: Latest available closing price in data
- **Change %**: Predicted percentage change
- **XGB Prob**: XGBoost buy signal probability (higher = stronger buy)

---

## Troubleshooting

### If `predict_today.py` is not found:
```powershell
# Check if file exists
ls predict_today.py

# If missing, check for similar files
ls *predict*.py
```

### If predictions show old dates:
```powershell
# The script uses today's date automatically
# Check the output file name: predictions_today_YYYYMMDD.csv
# The date in filename is today's date
```

### If no predictions generated:
```powershell
# Check if ohlcv_multiticker.csv exists
ls ohlcv_multiticker.csv

# Check data range
python -c "import pandas as pd; df = pd.read_csv('ohlcv_multiticker.csv', parse_dates=['date']); print(f'Date range: {df[\"date\"].min()} to {df[\"date\"].max()}')"
```

---

## Recommended Workflow

**For Daily Use:**
```powershell
# 1. Generate today's predictions (takes 5-10 minutes)
python predict_today.py

# 2. View top predictions
python -c "import pandas as pd; df = pd.read_csv('predictions_today_$(Get-Date -Format 'yyyyMMdd').csv'); print(df.nlargest(10, 'prediction_change_pct')[['ticker', 'predicted_price', 'prediction_change_pct']])"

# 3. Check in frontend
# Open http://localhost:3000/dashboard/trading
```

**For Full Analysis:**
```powershell
# 1. Get top portfolio
python xgboost_portfolio.py --top_k 20

# 2. Generate predictions
python predict_today.py

# 3. Export for frontend
python export_jsons.py

# 4. View in browser
npm run dev
```

---

## Quick Reference

| Command | Purpose | Time |
|---------|---------|------|
| `python predict_today.py` | Generate today's predictions | 5-10 min |
| `python xgboost_portfolio.py --top_k 20` | Get top portfolio | 2-5 min |
| `python run_lstm_pipeline.py --top_k 20` | Full pipeline | 15-30 min |
| `curl http://localhost:8000/api/signals/latest` | Get latest via API | Instant |

---

**🎯 Recommended: Just run `python predict_today.py` to see today's predictions!**

