# 🔧 Fix: Database Connection Error

## Problem

The backend server fails to start with this error:
```
psycopg2.OperationalError: connection to server at "localhost" port 5432 failed: Connection refused
```

## Solution Options

### **Option 1: Start PostgreSQL (Recommended for Full Features)**

**Using Docker (Easiest):**
```powershell
# Double-click: START_POSTGRES.bat
# OR run manually:
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15
```

**Then start backend:**
```powershell
cd backend
uvicorn main:app --reload --port 8000
```

---

### **Option 2: View API Docs Without Database (Quick Fix)**

**The server will now start even without PostgreSQL!**

The code has been fixed to handle database connection failures gracefully. You can:

1. **Start backend** (it will warn about database but continue):
```powershell
cd backend
uvicorn main:app --reload --port 8000
```

2. **Open API documentation:**
   - http://localhost:8000/docs ✅ (Works without database!)
   - http://localhost:8000/redoc ✅ (Works without database!)

3. **Note:** Database-dependent endpoints won't work, but you can view all API documentation.

---

## What Was Fixed

✅ Modified `backend/main.py` to catch database connection errors
✅ Server now starts even if PostgreSQL is not running
✅ API documentation is accessible without database
✅ Health check endpoint shows database status

---

## Verify It's Working

1. **Start backend:**
```powershell
cd backend
uvicorn main:app --reload --port 8000
```

2. **Check health:**
   - Open: http://localhost:8000/health
   - Should show: `{"status": "healthy", "database": "disconnected", "api_docs": "/docs"}`

3. **View API docs:**
   - Open: http://localhost:8000/docs
   - All endpoints and schemas should be visible!

---

## For Full Functionality

To enable all database features:

1. **Start PostgreSQL:**
```powershell
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15
```

2. **Restart backend** (it will auto-connect)

3. **Verify:**
   - http://localhost:8000/health should show `"database": "connected"`

---

**The server will now start successfully!** 🚀

