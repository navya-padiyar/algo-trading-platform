# 🚀 Quick Start Commands - Run Everything

## ✅ **Setup Verified**

- **Python**: 3.12.7 ✓
- **PyTorch**: 2.10.0 ✓ (LSTM ready!)
- **pandas**: 2.1.3 ✓
- **All dependencies**: Installed ✓

---

## 📋 **EXACT COMMANDS TO RUN**

### **🔹 Step 1: XGBoost Portfolio Selection**

```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"
py xgboost_portfolio.py --top_k 20
```

**Expected Output:**
- `signals_for_tradingview.csv` created
- Portfolio selected from S&P 500 stocks

---

### **🔹 Step 2: Compare Portfolio vs QQQ**

```powershell
py compare_vs_nasdaq.py
```

**Expected Output:**
- `portfolio_vs_qqq.csv` created
- Performance comparison calculated

---

### **🔹 Step 3: Export JSONs for Frontend**

```powershell
py export_jsons.py
```

**Expected Output:**
- `public/portfolio.json` ✓
- `public/portfolio_vs_qqq.json` ✓

---

### **🔹 Step 4: Run LSTM Price Predictions (PyTorch)**

**Option A: Using Batch Script (Easiest)**
```powershell
run_lstm_simple.bat
```

**Option B: Manual Execution**
```powershell
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace --ExecutePreprocessor.timeout=3600
py export_jsons.py
```

**Expected Output:**
- `lstm_preds.csv` created
- `public/lstm_preds.json` created
- Predictions for XGBoost portfolio stocks only

---

### **🔹 Step 5: Start Frontend**

```powershell
npm run dev
```

**Open Browser:** http://localhost:3000

**View Results:**
- **Analytics**: http://localhost:3000/dashboard/analytics
- **Models**: http://localhost:3000/dashboard/models
- **Trading**: http://localhost:3000/dashboard/trading

---

## 🗄️ **DBMS ASPECT CHANGES (NEW!)**

### **What Was Added:**

1. **Hybrid Database Backend** (`backend/` folder)
   - **PostgreSQL**: BCNF-normalized SQL for financial auditability
   - **MongoDB**: NoSQL for high-velocity time-series data

2. **Database Schema (PostgreSQL)**

   **Tables:**
   ```
   sector_ref (PK: sector_id)
   ├── sector_name (Unique)
   │
   stock (PK: stock_id)
   ├── ticker (Unique)
   ├── company_name
   └── sector_id (FK → sector_ref)
   │
   prediction_model (PK: model_id)
   ├── algorithm_name (LSTM, XGBoost)
   ├── version
   ├── status (ACTIVE/INACTIVE)
   ├── sharpe_ratio
   ├── hyperparameters (JSONB)
   └── training_date
   │
   trading_account (PK: account_id)
   ├── account_name (Unique)
   └── current_balance
   │
   transaction_log (PK: transaction_id)
   ├── stock_id (FK → stock)
   ├── model_id (FK → prediction_model)
   ├── account_id (FK → trading_account)
   ├── trade_type (BUY/SELL)
   ├── price, quantity, commission
   ├── total_value
   └── timestamp (Immutable audit trail)
   ```

3. **MongoDB Collections**

   **Collections:**
   ```
   daily_prices
   ├── ticker, date
   ├── open, high, low, close, adj_close
   └── volume
   
   technical_features
   ├── ticker, date
   ├── rsi, macd, sma_20/50/200
   ├── bb_upper/middle/lower
   ├── atr, garman_klass_vol
   └── beta_* (Fama-French factors)
   
   lstm_predictions
   ├── ticker, date
   ├── prediction, confidence
   └── model_version
   ```

4. **BCNF Normalization Benefits**

   - **No Update Anomalies**: Sector names stored once
   - **Referential Integrity**: Foreign keys ensure consistency
   - **Audit Trail**: Immutable transaction_log prevents tampering
   - **Data Integrity**: ACID compliance for financial data

5. **FastAPI Backend Endpoints**

   ```
   POST /api/trades/place-order      → Execute trade (atomic)
   GET  /api/trades/history          → Trade history
   GET  /api/positions/              → Open positions with P&L
   GET  /api/models/                 → ML model list
   GET  /api/analytics/dashboard     → Complete analytics
   POST /api/lstm/run                → Execute LSTM pipeline
   ```

### **How DBMS Works:**

**Current Flow (File-Based - Still Works):**
```
Python Scripts → CSV → export_jsons.py → JSON → Frontend
```

**New Flow (Database-Based - Optional):**
```
Python Scripts → PostgreSQL/MongoDB → FastAPI → Frontend API Calls
```

### **To Use Database Backend:**

**1. Setup Databases:**
```powershell
# PostgreSQL
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15

# MongoDB
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:7
```

**2. Start Backend:**
```powershell
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

**3. API Docs:** http://localhost:8000/docs

---

## ✅ **Verification Checklist**

After running all commands:

- [ ] `public/portfolio.json` exists
- [ ] `public/portfolio_vs_qqq.json` exists
- [ ] `public/lstm_preds.json` exists
- [ ] Frontend shows graphs on Analytics page
- [ ] Frontend shows portfolio table on Models page
- [ ] Frontend shows LSTM predictions on Trading page

---

## 🎯 **All-in-One Command Chain**

**Copy-paste this entire block:**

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

# 6. Start Frontend (separate terminal)
npm run dev
```

---

## 📊 **Expected Files After Running**

```
✓ signals_for_tradingview.csv
✓ portfolio_vs_qqq.csv
✓ lstm_preds.csv
✓ public/portfolio.json
✓ public/portfolio_vs_qqq.json
✓ public/lstm_preds.json
```

---

**Everything is ready! Run the commands above.** 🚀


