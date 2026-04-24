# 🚀 Complete Project Run Commands

## ✅ **Current Setup Status**

- **Python Version**: 3.12.7 ✓ (Compatible with all dependencies)
- **LSTM Framework**: PyTorch (works with Python 3.12+)
- **Database**: Hybrid architecture (PostgreSQL + MongoDB) - **NEW!**

---

## 📋 **Step-by-Step Commands**

### **Step 1: Verify Python & Dependencies**

```powershell
# Check Python version (should be 3.12.x)
py --version

# Verify all LSTM dependencies
py -c "import pandas, torch, numpy, yfinance, sklearn; print('✓ All dependencies OK')"
```

**Expected Output:**
```
Python 3.12.7
✓ All dependencies OK
```

---

### **Step 2: Run XGBoost Portfolio Selection**

```powershell
# Navigate to project folder
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# Run XGBoost to select top K stocks
py xgboost_portfolio.py --top_k 20

# Export portfolio to JSON for frontend
py export_jsons.py
```

**What this does:**
- Trains XGBoost model on S&P 500 stocks
- Selects top 20 stocks based on ML probabilities
- Saves `signals_for_tradingview.csv` and `public/portfolio.json`

---

### **Step 3: Compare Portfolio vs QQQ (Benchmark)**

```powershell
# Compare portfolio performance against NASDAQ QQQ
py compare_vs_nasdaq.py

# Export comparison to JSON
py export_jsons.py
```

**What this does:**
- Builds equal-weight portfolio from XGBoost selections
- Downloads QQQ data
- Calculates equity curve comparison
- Saves `portfolio_vs_qqq.csv` and `public/portfolio_vs_qqq.json`

---

### **Step 4: Run LSTM Price Predictions (PyTorch)**

**Option A: Using Batch Script (Easiest)**
```powershell
# Double-click or run:
run_lstm_simple.bat
```

**Option B: Manual Execution**
```powershell
# Execute PyTorch LSTM notebook
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace --ExecutePreprocessor.timeout=3600

# Export LSTM predictions to JSON
py export_jsons.py
```

**What this does:**
- Loads XGBoost portfolio tickers (only predicts for selected stocks)
- Downloads historical price data for portfolio stocks
- Trains PyTorch LSTM model for each ticker
- Generates price predictions
- Saves `lstm_preds.csv` and `public/lstm_preds.json`

---

### **Step 5: Start Frontend (Next.js)**

```powershell
# Install Node.js dependencies (first time only)
npm install

# Start development server
npm run dev
```

**Frontend will be available at:** http://localhost:3000

---

### **Step 6: View Results in Frontend**

1. **Analytics Page**: http://localhost:3000/dashboard/analytics
   - Portfolio vs QQQ graph
   - Unsupervised strategy vs SPY graph

2. **Models Page**: http://localhost:3000/dashboard/models
   - Top K portfolio table (from XGBoost)
   - LSTM pipeline controls

3. **Trading Page**: http://localhost:3000/dashboard/trading
   - LSTM price predictions for selected stock
   - Real-time price display

---

## 🔄 **All-in-One Command Chain**

**For quick execution, run these in sequence:**

```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# 1. XGBoost Portfolio
py xgboost_portfolio.py --top_k 20

# 2. Compare vs QQQ
py compare_vs_nasdaq.py

# 3. Export JSONs
py export_jsons.py

# 4. Run LSTM (PyTorch)
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace --ExecutePreprocessor.timeout=3600

# 5. Export LSTM JSONs
py export_jsons.py

# 6. Start Frontend (in separate terminal)
npm run dev
```

---

## 🗄️ **DBMS Aspect Changes (NEW!)**

### **What Changed:**

1. **Hybrid Database Architecture Added**
   - **PostgreSQL (SQL)**: BCNF-normalized for financial auditability
   - **MongoDB (NoSQL)**: High-velocity time-series data

2. **New Backend Structure** (`backend/` folder)
   - FastAPI application
   - SQLAlchemy models (BCNF normalized)
   - MongoDB Motor models
   - API routers matching frontend

3. **Database Schema (PostgreSQL)**

   **Tables Created:**
   - `sector_ref` - Sector reference data
   - `stock` - Stock master table
   - `prediction_model` - ML model registry
   - `trading_account` - Account balances
   - `transaction_log` - Immutable transaction audit trail

   **BCNF Normalization:**
   - Eliminates update anomalies
   - Ensures referential integrity
   - Provides audit trail

4. **MongoDB Collections**

   **Collections:**
   - `daily_prices` - OHLCV data (time-series)
   - `technical_features` - Pre-calculated indicators
   - `lstm_predictions` - Model outputs

5. **API Endpoints (FastAPI)**

   **Available Endpoints:**
   - `POST /api/trades/place-order` - Execute trades
   - `GET /api/trades/history` - Trade history
   - `GET /api/positions/` - Open positions
   - `GET /api/models/` - ML models
   - `GET /api/analytics/dashboard` - Analytics
   - `POST /api/lstm/run` - LSTM pipeline

### **How to Use DBMS Backend:**

**Step 1: Setup Databases**
```powershell
# PostgreSQL (Docker)
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15

# MongoDB (Docker)
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:7
```

**Step 2: Start Backend**
```powershell
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

**Step 3: API Documentation**
- Swagger UI: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### **Current Data Flow:**

**Existing (File-Based):**
```
Python Scripts → CSV Files → export_jsons.py → JSON Files → Frontend
```

**New (Database-Based - Optional):**
```
Python Scripts → PostgreSQL/MongoDB → FastAPI Backend → Frontend API Calls
```

**Note:** The file-based approach still works! The database backend is an **addition** for production-grade features.

---

## ✅ **Verification Checklist**

After running commands, verify:

- [ ] `public/portfolio.json` exists (XGBoost portfolio)
- [ ] `public/portfolio_vs_qqq.json` exists (benchmark comparison)
- [ ] `public/lstm_preds.json` exists (LSTM predictions)
- [ ] Frontend shows graphs on Analytics page
- [ ] Frontend shows portfolio table on Models page
- [ ] Frontend shows LSTM predictions on Trading page

---

## 🐛 **Troubleshooting**

### **LSTM Not Working?**

1. **Check PyTorch:**
   ```powershell
   py -c "import torch; print(torch.__version__)"
   ```

2. **Check Notebook:**
   - Make sure you're using `AlgoTrading_Project_lstm_pytorch.ipynb` (not TensorFlow version)

3. **Check Portfolio:**
   - Ensure `public/portfolio.json` exists (run XGBoost first)

### **Frontend Not Showing Data?**

1. **Check JSON Files:**
   ```powershell
   dir public\*.json
   ```

2. **Check Browser Console:**
   - Open DevTools (F12)
   - Look for fetch errors

3. **Verify Frontend is Running:**
   - Check http://localhost:3000 is accessible

---

## 📊 **Expected Output Files**

After running all commands:

```
AlgoTrading_Project/
├── signals_for_tradingview.csv      ✓ XGBoost signals
├── portfolio_vs_qqq.csv             ✓ Performance comparison
├── lstm_preds.csv                   ✓ LSTM predictions
├── public/
│   ├── portfolio.json               ✓ Portfolio for frontend
│   ├── portfolio_vs_qqq.json       ✓ Equity curve
│   └── lstm_preds.json              ✓ Predictions
└── backend/                         ✓ NEW: FastAPI backend
```

---

## 🎯 **Quick Reference**

| Task | Command |
|------|---------|
| XGBoost Portfolio | `py xgboost_portfolio.py --top_k 20` |
| Compare vs QQQ | `py compare_vs_nasdaq.py` |
| Export JSONs | `py export_jsons.py` |
| Run LSTM | `jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace` |
| Start Frontend | `npm run dev` |
| Start Backend | `cd backend && uvicorn main:app --reload` |

---

**All commands are ready to run!** 🚀


