# 🚀 Production-Ready Run Commands

Complete step-by-step guide to run the Algo Trading Platform in production mode.

---

## 📋 Prerequisites

- **Python 3.9+** (3.11 or 3.12 recommended for TensorFlow, 3.14 works with PyTorch)
- **Node.js 18+** and npm
- **PostgreSQL 14+** (for SQL database)
- **MongoDB 6+** (for time-series data)
- **Git** (for cloning if needed)

---

## 🔧 Step 1: Environment Setup

### 1.1 Navigate to Project Directory

```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"
```

### 1.2 Create Python Virtual Environment (Recommended)

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# Windows CMD:
.\venv\Scripts\activate.bat
```

### 1.3 Install Python Dependencies

```powershell
# Install backend dependencies
cd backend
pip install -r requirements.txt

# Install ML dependencies (from project root)
cd ..
pip install pandas numpy yfinance xgboost scikit-learn ta lxml beautifulsoup4 requests nbconvert ipykernel

# For PyTorch (Python 3.14 compatible)
pip install torch torchvision torchaudio

# For TensorFlow (Python 3.11/3.12 only)
# pip install tensorflow
```

### 1.4 Install Frontend Dependencies

```powershell
# From project root
npm install
```

---

## 🗄️ Step 2: Database Setup

### 2.1 Start PostgreSQL

```powershell
# Option A: If PostgreSQL is installed as a service
# Start PostgreSQL service (usually auto-starts)

# Option B: Using Docker
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:14

# Option C: Manual start (Windows)
# Start PostgreSQL from Services or pgAdmin
```

### 2.2 Create Database (if not exists)

```powershell
# Connect to PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE algotrading;

# Exit
\q
```

### 2.3 Start MongoDB

```powershell
# Option A: If MongoDB is installed as a service
# Start MongoDB service (usually auto-starts)

# Option B: Using Docker
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:6

# Option C: Manual start (Windows)
# Start MongoDB from Services or MongoDB Compass
```

### 2.4 Verify Database Connections

```powershell
# Test PostgreSQL connection
psql -U postgres -d algotrading -c "SELECT 1;"

# Test MongoDB connection
mongosh --eval "db.adminCommand('ping')"
```

---

## 🔄 Step 3: Initialize Backend Database

### 3.1 Set Environment Variables (Optional)

Create `.env` file in `backend/` directory:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/algotrading
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=algotrading_ts
FRONTEND_ORIGIN=http://localhost:3000
DEBUG=false
```

### 3.2 Initialize Database Schema

```powershell
cd backend

# The database schema will be auto-created on first run
# Or manually initialize:
python -c "from database import init_sql_db; init_sql_db(); print('Database initialized')"
```

---

## 🚀 Step 4: Start Backend Server

### 4.1 Start FastAPI Backend

```powershell
cd backend

# Option A: Using uvicorn directly
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Option B: Using Python
python main.py

# Option C: Using the provided batch file (Windows)
# START_BACKEND.bat
```

**Backend will be available at**: `http://localhost:8000`
**API Documentation**: `http://localhost:8000/docs`

### 4.2 Verify Backend Health

```powershell
# Test health endpoint
curl http://localhost:8000/health

# Or open in browser
# http://localhost:8000/health
```

---

## 📊 Step 5: Generate ML Data (Optional - for Demo)

### 5.1 Run XGBoost Portfolio Selection

```powershell
# From project root
python xgboost_portfolio.py --top_k 20

# This generates:
# - signals_for_tradingview.csv
# - portfolio.csv (if generated)
```

### 5.2 Run LSTM Predictions

```powershell
# Option A: Using PyTorch (Python 3.14 compatible)
python run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31 --skip_xgboost --skip_comparison

# Option B: Using Jupyter Notebook
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace

# This generates:
# - lstm_preds.csv
```

### 5.3 Export Data for Frontend

```powershell
# Convert CSV to JSON for frontend
python export_jsons.py

# This creates:
# - public/portfolio.json
# - public/portfolio_vs_qqq.json
# - public/lstm_preds.json
```

---

## 🎨 Step 6: Start Frontend

### 6.1 Start Next.js Development Server

```powershell
# From project root
npm run dev

# Or on port 3001 (if 3000 is occupied)
npm run dev:3001
```

**Frontend will be available at**: `http://localhost:3000`

### 6.2 Build for Production (Optional)

```powershell
# Build production bundle
npm run build

# Start production server
npm start
```

---

## ✅ Step 7: Verify Everything Works

### 7.1 Check Backend API

```powershell
# Health check
curl http://localhost:8000/health

# Get models
curl http://localhost:8000/api/models/

# Get positions
curl http://localhost:8000/api/positions/?account_id=1
```

### 7.2 Check Frontend

1. Open `http://localhost:3000` in browser
2. Login with any email/password (demo mode)
3. Navigate to:
   - **Dashboard**: `http://localhost:3000/dashboard`
   - **Trading**: `http://localhost:3000/dashboard/trading`
   - **Positions**: `http://localhost:3000/dashboard/positions`
   - **Analytics**: `http://localhost:3000/dashboard/analytics`
   - **Models**: `http://localhost:3000/dashboard/models`

---

## 🔄 Quick Start (After Initial Setup)

If databases and dependencies are already set up:

```powershell
# Terminal 1: Start Backend
cd backend
uvicorn main:app --reload --port 8000

# Terminal 2: Start Frontend
cd ..
npm run dev

# Terminal 3: Generate ML Data (if needed)
python xgboost_portfolio.py --top_k 20
python run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31 --skip_xgboost
python export_jsons.py
```

---

## 🐛 Troubleshooting

### Backend Issues

**Issue**: `Database connection failed`
```powershell
# Check PostgreSQL is running
psql -U postgres -d algotrading -c "SELECT 1;"

# Check MongoDB is running
mongosh --eval "db.adminCommand('ping')"

# Verify environment variables in backend/.env
```

**Issue**: `Module not found`
```powershell
# Reinstall dependencies
cd backend
pip install -r requirements.txt
```

**Issue**: `Port 8000 already in use`
```powershell
# Use different port
uvicorn main:app --reload --port 8001

# Update FRONTEND_ORIGIN in backend/.env
```

### Frontend Issues

**Issue**: `Cannot connect to backend`
```powershell
# Check backend is running
curl http://localhost:8000/health

# Update API URL in lib/api.ts if backend is on different port
# Or set NEXT_PUBLIC_API_URL environment variable
```

**Issue**: `Port 3000 already in use`
```powershell
# Use port 3001
npm run dev:3001
```

### Database Issues

**Issue**: `Table does not exist`
```powershell
# Reinitialize database
cd backend
python -c "from database import init_sql_db; init_sql_db()"
```

**Issue**: `MongoDB connection failed`
```powershell
# Check MongoDB is running
mongosh --eval "db.adminCommand('ping')"

# Check MONGODB_URL in backend/.env
```

---

## 📝 Environment Variables Reference

### Backend (.env in backend/ directory)

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/algotrading
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=algotrading_ts
FRONTEND_ORIGIN=http://localhost:3000
DEBUG=false
```

### Frontend (.env.local in project root)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## 🎯 Production Deployment Checklist

- [ ] PostgreSQL database is running and accessible
- [ ] MongoDB is running and accessible
- [ ] Backend server starts without errors
- [ ] Frontend builds successfully
- [ ] API endpoints respond correctly
- [ ] Database schema is initialized
- [ ] Environment variables are set
- [ ] CORS is configured correctly
- [ ] Error logging is enabled
- [ ] Health checks are working

---

## 📚 Additional Resources

- **Backend API Docs**: `http://localhost:8000/docs`
- **Architecture**: `backend/ARCHITECTURE.md`
- **Database Schema**: `backend/models/sql_models.py`
- **Frontend API Client**: `lib/api.ts`

---

**Happy Trading! 📈🚀**

