# 🚀 Quick Start: ML Signals API

## What's New?

Your ML pipeline signals (XGBoost + LSTM) are now accessible via REST API as JSON!

## Quick Test

### 1. Start Backend
```powershell
cd backend
uvicorn main:app --reload --port 8000
```

### 2. Run Your Pipeline (if not already done)
```powershell
# Generate XGBoost signals
python xgboost_portfolio.py --top_k 20

# Generate LSTM predictions
python run_lstm_pipeline.py --top_k 20
```

### 3. Test the API

**In Browser:**
- http://localhost:8000/api/signals/
- http://localhost:8000/api/signals/latest
- http://localhost:8000/api/signals/?ticker=AAPL

**Or with curl:**
```bash
curl http://localhost:8000/api/signals/latest
```

### 4. Use in Frontend

```typescript
import { getLatestSignals, getMLSignals } from '@/lib/api'

// Get latest signals for all tickers
const signals = await getLatestSignals()

// Get all signals for AAPL
const aaplSignals = await getMLSignals({ ticker: 'AAPL' })

console.log(signals.signals) // Array of signal objects
```

## Available Endpoints

1. **GET /api/signals/** - All signals (XGBoost + LSTM)
2. **GET /api/signals/xgboost** - XGBoost signals only
3. **GET /api/signals/lstm** - LSTM predictions only
4. **GET /api/signals/latest** - Latest signal per ticker

## Query Parameters

- `ticker` - Filter by ticker (e.g., `?ticker=AAPL`)
- `date_from` - Start date (e.g., `?date_from=2024-01-01`)
- `date_to` - End date (e.g., `?date_to=2024-01-31`)

## Example Response

```json
{
  "success": true,
  "count": 20,
  "signals": [
    {
      "date": "2024-01-15T00:00:00",
      "ticker": "AAPL",
      "close": 178.25,
      "ml_prob": 0.75,
      "prediction": 180.50,
      "confidence": 0.82,
      "signal_type": "combined"
    }
  ]
}
```

## Frontend Functions

All available in `lib/api.ts`:
- `getMLSignals(params?)` - Get all signals
- `getXGBoostSignals(params?)` - XGBoost only
- `getLSTMSignals(params?)` - LSTM only
- `getLatestSignals(ticker?)` - Latest per ticker

---

**Your signals are now accessible as JSON!** 📡

