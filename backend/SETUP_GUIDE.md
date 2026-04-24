# FastAPI Backend Setup Guide

## 🎯 Overview

This FastAPI backend implements a **hybrid database architecture**:
- **PostgreSQL**: BCNF-normalized SQL for financial auditability
- **MongoDB**: High-velocity NoSQL for time-series data

## 📋 Prerequisites

1. **Python 3.9+**
2. **PostgreSQL 12+** (or Docker)
3. **MongoDB 5+** (or Docker)
4. **pip** and **virtualenv**

## 🚀 Step-by-Step Setup

### **Step 1: Create Virtual Environment**

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### **Step 2: Install Dependencies**

```bash
pip install -r requirements.txt
```

### **Step 3: Setup PostgreSQL**

**Option A: Docker (Recommended)**
```bash
docker run -d \
  --name postgres-algotrading \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=algotrading \
  -p 5432:5432 \
  postgres:15
```

**Option B: Local Installation**
```bash
# Create database
createdb algotrading

# Or using psql:
psql -U postgres
CREATE DATABASE algotrading;
```

### **Step 4: Setup MongoDB**

**Option A: Docker (Recommended)**
```bash
docker run -d \
  --name mongodb-algotrading \
  -p 27017:27017 \
  mongo:7
```

**Option B: Local Installation**
```bash
# Install MongoDB locally and start service
mongod --dbpath /path/to/data
```

### **Step 5: Configure Environment**

Create `.env` file:
```bash
cp .env.example .env
```

Edit `.env`:
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/algotrading
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=algotrading_ts
FRONTEND_ORIGIN=http://localhost:3000
DEBUG=false
```

### **Step 6: Initialize Database**

The SQL tables will be created automatically on first run. To manually initialize:

```python
from database import init_sql_db
init_sql_db()
```

### **Step 7: Run Backend**

```bash
# Development (with auto-reload)
uvicorn main:app --reload --port 8000

# Production
uvicorn main:app --host 0.0.0.0 --port 8000
```

### **Step 8: Verify Setup**

1. **Health Check**: http://localhost:8000/health
2. **API Docs**: http://localhost:8000/docs
3. **ReDoc**: http://localhost:8000/redoc

## 🔗 Frontend Integration

The backend is configured to work with your Next.js frontend:

1. **CORS**: Already configured for `http://localhost:3000`
2. **API Endpoints**: Match frontend expectations
3. **Response Format**: camelCase/snake_case compatible

### **Update Frontend API Calls**

Replace static JSON files with API calls:

```typescript
// Before (static JSON)
fetch('/portfolio.json')

// After (API call)
fetch('http://localhost:8000/api/models/portfolio')
```

## 📊 Database Schema

### **PostgreSQL Tables (BCNF Normalized)**

```
sector_ref
├── sector_id (PK)
└── sector_name (Unique)

stock
├── stock_id (PK)
├── ticker (Unique)
├── company_name
└── sector_id (FK → sector_ref)

prediction_model
├── model_id (PK)
├── algorithm_name
├── version
├── status
├── sharpe_ratio
├── hyperparameters (JSONB)
└── training_date

trading_account
├── account_id (PK)
├── account_name (Unique)
└── current_balance

transaction_log
├── transaction_id (PK)
├── stock_id (FK → stock)
├── model_id (FK → prediction_model)
├── account_id (FK → trading_account)
├── trade_type (BUY/SELL)
├── price
├── quantity
├── commission
├── total_value
└── timestamp
```

### **MongoDB Collections**

```
daily_prices
├── ticker
├── date
├── open, high, low, close
├── adj_close
└── volume

technical_features
├── ticker
├── date
├── rsi, macd, sma_20/50/200
├── bb_upper/middle/lower
├── atr, garman_klass_vol
└── beta_* (Fama-French factors)

lstm_predictions
├── ticker
├── date
├── prediction
├── confidence
└── model_version
```

## 🧪 Testing Endpoints

### **Create Test Data**

```python
# Create sector
POST /api/sectors/
{"sector_name": "Technology"}

# Create stock
POST /api/stocks/
{"ticker": "AAPL", "company_name": "Apple Inc.", "sector_id": 1}

# Create model
POST /api/models/
{
  "algorithm_name": "LSTM",
  "version": "v2.1",
  "hyperparameters": {"epochs": 100},
  "sharpe_ratio": 1.85
}

# Create account
POST /api/accounts/
{"account_name": "Main Account"}
```

### **Execute Trade**

```bash
POST /api/trades/place-order
{
  "ticker": "AAPL",
  "trade_type": "BUY",
  "order_method": "MARKET",
  "quantity": 10,
  "account_id": 1,
  "model_id": 1
}
```

## 🐛 Troubleshooting

### **Database Connection Errors**

1. Check PostgreSQL is running: `docker ps` or `pg_isready`
2. Verify connection string in `.env`
3. Check firewall/port access

### **MongoDB Connection Errors**

1. Check MongoDB is running: `docker ps` or `mongosh`
2. Verify MongoDB URL in `.env`
3. Check network connectivity

### **CORS Errors**

1. Verify `FRONTEND_ORIGIN` in `.env` matches your frontend URL
2. Check browser console for CORS errors
3. Ensure backend is running on correct port

## 📚 Next Steps

1. **Seed Data**: Create initial sectors, stocks, and accounts
2. **Migrate Data**: Import existing CSV/JSON data to databases
3. **Integrate Frontend**: Update frontend API calls
4. **Add Authentication**: Implement JWT/auth if needed
5. **Add Tests**: Write unit/integration tests

## 🔐 Security Notes

- Change default PostgreSQL password in production
- Use environment variables for sensitive data
- Enable SSL/TLS for database connections in production
- Implement rate limiting for API endpoints
- Add authentication/authorization middleware

