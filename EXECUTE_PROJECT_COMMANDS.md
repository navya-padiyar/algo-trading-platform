# 🚀 Complete Project Execution Commands

## Quick Start Guide

### **Option 1: Development Mode (Recommended)**

```powershell
# 1. Start Backend (FastAPI)
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# 2. Start Frontend (Next.js) - In a NEW terminal
cd ..
npm install
npm run dev
```

**Access Points:**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- DBMS Page: http://localhost:3000/dashboard/dbms

---

### **Option 2: Production Mode**

```powershell
# 1. Build Frontend
npm run build

# 2. Start Frontend (Production)
npm start

# 3. Start Backend (in separate terminal)
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

**Note:** `npm start` requires `npm run build` to be run first!

---

## 📋 Complete Step-by-Step Commands

### **Step 1: Setup Databases (PostgreSQL + MongoDB)**

**Using Docker (Easiest):**
```powershell
# PostgreSQL
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15

# MongoDB
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:7

# Verify they're running
docker ps
```

**Or Install Locally:**
- PostgreSQL: Download from https://www.postgresql.org/download/
- MongoDB: Download from https://www.mongodb.com/try/download/community

---

### **Step 2: Setup Python Backend**

```powershell
# Navigate to backend folder
cd backend

# Create virtual environment (if not exists)
py -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Initialize database tables
py -c "from database import init_sql_db; init_sql_db(); print('Database initialized')"

# Start FastAPI server
uvicorn main:app --reload --port 8000
```

**Backend will be available at:** http://localhost:8000

---

### **Step 3: Setup Frontend**

```powershell
# Navigate to project root
cd ..

# Install Node.js dependencies (first time only)
npm install

# Start development server
npm run dev
```

**Frontend will be available at:** http://localhost:3000

---

### **Step 4: Run ML Models (Optional)**

```powershell
# 1. XGBoost Portfolio Selection
py xgboost_portfolio.py --top_k 20

# 2. Compare vs QQQ Benchmark
py compare_vs_nasdaq.py

# 3. Export to JSON for frontend
py export_jsons.py

# 4. Run LSTM Predictions (PyTorch)
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace --ExecutePreprocessor.timeout=3600

# 5. Export LSTM results
py export_jsons.py
```

---

## 🗄️ DBMS Component Access

### **Access DBMS Page:**
1. Start frontend: `npm run dev`
2. Navigate to: http://localhost:3000/dashboard/dbms
3. Or click "DBMS" in the sidebar navigation

### **DBMS Features:**
- ✅ **SQL Queries Tab**: 8 predefined SQL queries with execute functionality
- ✅ **Database Schema Tab**: Complete BCNF-normalized schema documentation
- ✅ **Custom Query Tab**: Execute custom SQL queries (SELECT only for security)

### **Available SQL Queries:**
1. Get All Stocks
2. Get Transaction History
3. Get Account Balance
4. Get Active Models
5. Get Portfolio Holdings
6. Get Trade Statistics
7. Get Sector Distribution
8. Get Recent Transactions

---

## 🔧 Troubleshooting

### **Issue: `npm start` not working**

**Solution:**
```powershell
# npm start requires the project to be built first
npm run build
npm start
```

**Or use development mode instead:**
```powershell
npm run dev
```

---

### **Issue: Backend not connecting to database**

**Check:**
1. PostgreSQL is running: `docker ps` or check service
2. Connection string in `backend/.env` or `backend/database.py`
3. Default: `postgresql://postgres:postgres@localhost:5432/algotrading`

**Fix:**
```powershell
# Create .env file in backend folder
cd backend
echo "DATABASE_URL=postgresql://postgres:postgres@localhost:5432/algotrading" > .env
echo "MONGODB_URL=mongodb://localhost:27017" >> .env
```

---

### **Issue: Frontend not showing data**

**Check:**
1. Backend is running on port 8000
2. CORS is enabled (should be by default)
3. Check browser console for errors (F12)

**Fix:**
```powershell
# Verify backend is running
curl http://localhost:8000/health

# Should return: {"status":"healthy","database":"connected"}
```

---

### **Issue: Port already in use**

**Solution:**
```powershell
# Find process using port 3000
netstat -ano | findstr :3000

# Find process using port 8000
netstat -ano | findstr :8000

# Kill process (replace PID with actual process ID)
taskkill /PID <PID> /F
```

---

## 📊 Database Schema Overview

### **PostgreSQL Tables (BCNF Normalized):**

1. **sector_ref** - Sector reference data
2. **stock** - Stock master table
3. **prediction_model** - ML model registry
4. **trading_account** - Account balances
5. **transaction_log** - Immutable transaction audit trail

### **MongoDB Collections:**

1. **daily_prices** - OHLCV time-series data
2. **technical_features** - Pre-calculated indicators
3. **lstm_predictions** - Model predictions

---

## 🎯 Quick Reference Commands

| Task | Command |
|------|---------|
| Start Backend | `cd backend && uvicorn main:app --reload` |
| Start Frontend (Dev) | `npm run dev` |
| Start Frontend (Prod) | `npm run build && npm start` |
| Setup Databases | `docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15` |
| Initialize DB Tables | `cd backend && py -c "from database import init_sql_db; init_sql_db()"` |
| Run XGBoost | `py xgboost_portfolio.py --top_k 20` |
| Run LSTM | `jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace` |
| Export Data | `py export_jsons.py` |

---

## 🌐 Access URLs

- **Frontend Dashboard**: http://localhost:3000/dashboard
- **DBMS Page**: http://localhost:3000/dashboard/dbms
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

---

## ✅ Verification Checklist

After running all commands, verify:

- [ ] Backend running on port 8000
- [ ] Frontend running on port 3000
- [ ] PostgreSQL database connected
- [ ] MongoDB database connected
- [ ] DBMS page accessible at /dashboard/dbms
- [ ] SQL queries execute successfully
- [ ] Database schema displays correctly

---

## 📝 Notes

- **Development Mode**: Use `npm run dev` for hot-reload and easier debugging
- **Production Mode**: Use `npm run build && npm start` for optimized production build
- **Database**: Both PostgreSQL and MongoDB are required for full functionality
- **DBMS Page**: Shows SQL queries, schema, and allows custom query execution

---

**All commands are ready to execute!** 🚀

