# 🗄️ Database Migration & Frontend Integration Guide

## ✅ **What Was Done**

1. ✅ **Database Migration Script** (`backend/migrate_data.py`)
   - Populates PostgreSQL with sectors, stocks, models, accounts
   - Populates MongoDB with daily prices, LSTM predictions, equity curves

2. ✅ **Frontend API Service** (`lib/api.ts`)
   - Centralized API client with automatic fallback to static JSON
   - Backward compatible - works with or without backend

3. ✅ **Updated Frontend Pages**
   - Analytics page uses backend API
   - Models page uses backend API
   - Trading page uses backend API for LSTM predictions

4. ✅ **Updated Backend Endpoints**
   - All endpoints now read from databases
   - Fallback to CSV/JSON files if databases are empty

---

## 🚀 **Step-by-Step Migration Process**

### **Step 1: Ensure Databases Are Running**

**Option A: Docker (Recommended)**
```powershell
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:7
```

**Option B: Skip Databases**
- Frontend will automatically fall back to static JSON files
- Everything still works!

---

### **Step 2: Create .env File**

Create `backend/.env`:
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/algotrading
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=algotrading_ts
FRONTEND_ORIGIN=http://localhost:3000
DEBUG=false
```

---

### **Step 3: Initialize Database Tables**

```powershell
cd backend
python -c "from database import init_sql_db; init_sql_db()"
```

**Expected Output:**
```
INFO: Tables created successfully
```

---

### **Step 4: Run Migration Script**

**Important:** Make sure you have CSV files in the project root:
- `signals_for_tradingview.csv` (for portfolio)
- `portfolio_vs_qqq.csv` (for equity curve)
- `ohlcv_multiticker.csv` (for daily prices)
- `lstm_preds.csv` (for LSTM predictions - optional)
- `unsupervised_vs_spy.csv` (for unsupervised curve - optional)

```powershell
cd backend
python migrate_data.py
```

**Expected Output:**
```
INFO: Migrating sectors and stocks...
INFO: Created sector: Technology (ID: 1)
INFO: Migrated 20 stocks
INFO: Migrating prediction models...
INFO: Created model: XGBoost v1.5
INFO: Migrating trading accounts...
INFO: Created account: Main Account (ID: 1)
INFO: Migrating daily prices to MongoDB...
INFO: Migrated 100000 daily price records to MongoDB
INFO: Migrating LSTM predictions to MongoDB...
INFO: Migrated 500 LSTM predictions to MongoDB
INFO: Migration completed!
```

---

### **Step 5: Verify Backend is Running**

```powershell
cd backend
uvicorn main:app --reload --port 8000
```

**Test Endpoints:**
- http://localhost:8000/health
- http://localhost:8000/api/models/portfolio
- http://localhost:8000/api/analytics/equity-curve?account_id=1

---

### **Step 6: Start Frontend**

```powershell
npm run dev
```

**Frontend will automatically:**
1. Try to connect to backend API (http://localhost:8000)
2. If backend is unavailable, fall back to static JSON files
3. Everything works seamlessly!

---

## 🔄 **How It Works**

### **Backend API Flow:**
```
Frontend Request → Backend API → Database Query → Response
                                      ↓
                              (If empty, fallback to CSV)
```

### **Frontend Fallback Flow:**
```
Frontend Request → Backend API (if available)
                      ↓ (if fails)
                  Static JSON Files
```

---

## 📊 **Data Flow**

### **Before Migration:**
```
Python Scripts → CSV → export_jsons.py → JSON → Frontend
```

### **After Migration:**
```
Python Scripts → CSV → migrate_data.py → Databases → Backend API → Frontend
                                                              ↓
                                                      (fallback to JSON)
```

---

## ✅ **Testing Checklist**

- [ ] Backend running on http://localhost:8000
- [ ] Databases running (PostgreSQL + MongoDB)
- [ ] Migration script completed successfully
- [ ] Frontend loads portfolio from API
- [ ] Frontend loads equity curve from API
- [ ] Frontend loads LSTM predictions from API
- [ ] Fallback to JSON works when backend is down

---

## 🐛 **Troubleshooting**

### **Migration Script Errors:**

**Error: "No module named 'motor'"**
```powershell
pip install motor pymongo
```

**Error: "Database connection failed"**
- Check databases are running: `docker ps`
- Verify `.env` file has correct credentials

**Error: "CSV file not found"**
- Run Python scripts first to generate CSV files:
  ```powershell
  python xgboost_portfolio.py --top_k 20
  python compare_vs_nasdaq.py
  python export_jsons.py
  ```

### **Frontend API Errors:**

**Error: "Failed to fetch"**
- Check backend is running: http://localhost:8000/health
- Check CORS settings in backend
- Frontend will automatically fall back to JSON files

**Error: "Empty data"**
- Run migration script to populate databases
- Or ensure JSON files exist in `/public` folder

---

## 🎯 **What's Next**

1. **Run Migration:**
   ```powershell
   cd backend
   python migrate_data.py
   ```

2. **Test Everything:**
   - Start backend: `uvicorn main:app --reload --port 8000`
   - Start frontend: `npm run dev`
   - Visit: http://localhost:3000/dashboard/analytics

3. **Verify Integration:**
   - Check browser console for API calls
   - Verify data loads from backend
   - Test fallback when backend is stopped

---

## 📝 **Notes**

- **Backward Compatible:** Frontend works with or without backend
- **Gradual Migration:** You can migrate data incrementally
- **No Breaking Changes:** Existing JSON files still work
- **Automatic Fallback:** Frontend handles errors gracefully

---

**🎉 Migration Complete! Your frontend is now integrated with the backend!**








