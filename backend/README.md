# FastAPI Backend - AI-Driven Stock Forecasting System

Production-grade backend with hybrid database architecture: **PostgreSQL (BCNF SQL)** + **MongoDB (NoSQL Time-Series)**

## 🏗️ Architecture

### **Hybrid Database Design**

1. **PostgreSQL (SQLAlchemy)** - BCNF Normalized
   - `Stock`, `Sector_Ref` - Reference data
   - `Prediction_Model` - ML model registry
   - `Trading_Account` - Account balances
   - `Transaction_Log` - Immutable audit trail

2. **MongoDB (Motor)** - High-Velocity Time-Series
   - `daily_prices` - OHLCV data
   - `technical_features` - Pre-calculated indicators (RSI, MACD, etc.)
   - `lstm_predictions` - Model outputs

## 📁 Project Structure

```
backend/
├── main.py                 # FastAPI application
├── database.py             # Database connections (SQL + NoSQL)
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── models/
│   ├── sql_models.py      # SQLAlchemy models (BCNF)
│   └── nosql_models.py    # MongoDB Pydantic models
├── schemas/
│   ├── request_schemas.py # Request validation
│   └── response_schemas.py # Response models
├── routers/
│   ├── trades.py          # Trade execution & history
│   ├── positions.py       # Open positions & P&L
│   ├── models.py          # ML model management
│   ├── analytics.py       # Analytics & dashboards
│   └── lstm.py            # LSTM pipeline execution
└── services/
    ├── trade_service.py   # Atomic trade execution
    └── analytics_service.py # SQL + NoSQL aggregation
```

## 🚀 Quick Start

### 1. **Install Dependencies**

```bash
cd backend
pip install -r requirements.txt
```

### 2. **Setup Databases**

**PostgreSQL:**
```bash
# Create database
createdb algotrading

# Or using Docker:
docker run -d \
  --name postgres-algotrading \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=algotrading \
  -p 5432:5432 \
  postgres:15
```

**MongoDB:**
```bash
# Using Docker:
docker run -d \
  --name mongodb-algotrading \
  -p 27017:27017 \
  mongo:7
```

### 3. **Configure Environment**

```bash
cp .env.example .env
# Edit .env with your database URLs
```

### 4. **Run Backend**

```bash
# Development
uvicorn main:app --reload --port 8000

# Production
uvicorn main:app --host 0.0.0.0 --port 8000
```

### 5. **API Documentation**

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📡 API Endpoints

### **Trades**
- `POST /api/trades/place-order` - Execute trade
- `GET /api/trades/history` - Trade history

### **Positions**
- `GET /api/positions/` - Open positions with P&L

### **Models**
- `GET /api/models/` - List all models
- `POST /api/models/` - Create model
- `PATCH /api/models/{id}/status` - Update status
- `GET /api/models/portfolio` - XGBoost portfolio

### **Analytics**
- `GET /api/analytics/equity-curve` - Portfolio vs QQQ
- `GET /api/analytics/unsupervised-curve` - Strategy vs SPY
- `GET /api/analytics/dashboard` - Complete dashboard

### **LSTM**
- `POST /api/lstm/run` - Execute LSTM pipeline
- `GET /api/lstm/predictions` - Get predictions

## 🔒 Key Features

### **Atomic Trade Execution**
- Single database transaction
- Updates `Trading_Account` balance
- Creates `Transaction_Log` entry
- Rollback on failure

### **Analytics Aggregator**
- Joins SQL (transactions, models) with NoSQL (prices, features)
- Real-time P&L calculation
- Equity curve generation

### **Frontend Integration**
- CORS configured for Next.js frontend
- Response schemas match frontend expectations
- camelCase/snake_case compatibility

## 🧪 Testing

```bash
# Run tests (when implemented)
pytest

# Test API endpoints
curl http://localhost:8000/health
```

## 📝 Notes

- **BCNF Normalization**: Eliminates update anomalies for financial auditability
- **Immutable Transaction Log**: Every trade creates a new record
- **Hybrid Queries**: Analytics service joins SQL + NoSQL data
- **Production Ready**: Error handling, logging, CORS, dependency injection


