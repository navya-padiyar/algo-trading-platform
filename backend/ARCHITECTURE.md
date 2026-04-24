# Backend Architecture Documentation

## 🏗️ Hybrid Database Architecture

### **Design Philosophy**

The system uses a **dual-database strategy** inspired by high-frequency quant trading platforms:

1. **PostgreSQL (SQL)**: BCNF-normalized for financial auditability
   - Immutable transaction logs
   - Referential integrity
   - ACID compliance
   - Audit trail

2. **MongoDB (NoSQL)**: Optimized for high-velocity time-series
   - Fast writes (OHLCV data)
   - Time-range queries
   - Flexible schema (technical indicators)
   - Horizontal scalability

### **Why This Architecture?**

- **SQL (PostgreSQL)**: Perfect for transactional data where consistency and auditability are critical
- **NoSQL (MongoDB)**: Perfect for time-series data where write speed and query flexibility matter

## 📊 Data Flow

### **Trade Execution Flow**

```
Frontend Request
    ↓
FastAPI Router (/api/trades/place-order)
    ↓
TradeService.execute_trade()
    ↓
[Atomic Transaction]
    ├── Update Trading_Account.balance (SQL)
    └── Create Transaction_Log entry (SQL)
    ↓
Response to Frontend
```

### **Analytics Flow**

```
Frontend Request (/api/analytics/dashboard)
    ↓
AnalyticsService
    ├── Query Transaction_Log (SQL) → Get trades
    ├── Query Daily_Price (NoSQL) → Get prices
    └── Join & Aggregate → Calculate metrics
    ↓
Response to Frontend
```

### **LSTM Pipeline Flow**

```
Frontend Request (/api/lstm/run)
    ↓
LSTM Router → Execute Python script
    ↓
Python Pipeline (run_lstm_pipeline.py)
    ├── Load XGBoost portfolio (from SQL/JSON)
    ├── Train LSTM models (PyTorch)
    └── Save predictions → MongoDB
    ↓
Response to Frontend
```

## 🔐 BCNF Normalization

### **Why BCNF?**

BCNF (Boyce-Codd Normal Form) eliminates update anomalies:

- **No redundant data**: Sector names stored once in `sector_ref`
- **Referential integrity**: Foreign keys ensure data consistency
- **Audit trail**: Immutable `transaction_log` prevents data tampering

### **Schema Design**

```
sector_ref (1) ──< (many) stock
stock (1) ──< (many) transaction_log
prediction_model (1) ──< (many) transaction_log
trading_account (1) ──< (many) transaction_log
```

## 🚀 Performance Optimizations

### **SQL Optimizations**

- **Indexes**: On `ticker`, `timestamp`, foreign keys
- **Connection Pooling**: SQLAlchemy pool (10 connections, 20 overflow)
- **Query Optimization**: Eager loading for relationships

### **NoSQL Optimizations**

- **Compound Indexes**: `{ticker: 1, date: -1}` for time-range queries
- **Async Operations**: Motor (async MongoDB driver)
- **Batch Writes**: Bulk insert for historical data

## 🔄 Atomic Operations

### **Trade Execution**

```python
# Single database transaction
with db.begin():
    account.balance -= total_cost  # Update balance
    transaction = TransactionLog(...)  # Create log
    db.add(transaction)
    # Commit or rollback together
```

**Benefits**:
- **Consistency**: Balance and log always match
- **Isolation**: No partial updates
- **Durability**: Guaranteed persistence

## 📡 API Design

### **RESTful Endpoints**

- `GET /api/trades/history` - List trades
- `POST /api/trades/place-order` - Execute trade
- `GET /api/positions/` - Get positions
- `GET /api/models/` - List models
- `GET /api/analytics/dashboard` - Analytics

### **Response Format**

- **Success**: `{success: true, data: {...}}`
- **Error**: `{success: false, error: "...", details: "..."}`

### **Frontend Compatibility**

- **camelCase**: Response fields match frontend expectations
- **CORS**: Configured for Next.js frontend
- **Error Handling**: Consistent error format

## 🧪 Testing Strategy

### **Unit Tests**

- Service layer logic
- Database operations (mocked)
- Schema validation

### **Integration Tests**

- API endpoints
- Database transactions
- SQL + NoSQL joins

### **E2E Tests**

- Full trade execution flow
- Analytics aggregation
- LSTM pipeline integration

## 🔒 Security Considerations

### **Current Implementation**

- **Input Validation**: Pydantic schemas
- **SQL Injection**: SQLAlchemy ORM (parameterized queries)
- **NoSQL Injection**: Motor (parameterized queries)
- **CORS**: Configured for specific origin

### **Production Recommendations**

- **Authentication**: JWT tokens
- **Authorization**: Role-based access control
- **Rate Limiting**: Prevent abuse
- **SSL/TLS**: Encrypt database connections
- **Secrets Management**: Environment variables / vault

## 📈 Scalability

### **Horizontal Scaling**

- **PostgreSQL**: Read replicas, connection pooling
- **MongoDB**: Sharding by ticker or date range
- **FastAPI**: Multiple workers (Gunicorn + Uvicorn)

### **Caching Strategy**

- **Redis**: Cache frequently accessed data
- **Model Predictions**: Cache LSTM outputs
- **Analytics**: Cache dashboard aggregations

## 🔍 Monitoring & Logging

### **Logging**

- **Structured Logging**: JSON format
- **Log Levels**: INFO, WARNING, ERROR
- **Request Tracking**: Correlation IDs

### **Metrics**

- **Database Performance**: Query execution time
- **API Performance**: Response time, throughput
- **Error Rates**: Failed requests, exceptions

## 🛠️ Development Workflow

1. **Local Development**: Docker Compose for databases
2. **Database Migrations**: Alembic (future)
3. **Code Quality**: Linting, type checking
4. **CI/CD**: Automated testing, deployment

## 📚 References

- **FastAPI**: https://fastapi.tiangolo.com/
- **SQLAlchemy**: https://www.sqlalchemy.org/
- **Motor**: https://motor.readthedocs.io/
- **BCNF**: Database normalization theory
- **Hybrid Architecture**: Quant trading system patterns


