# 📖 How to Open API Documentation Page (Swagger UI)

## Quick Solution

### **Method 1: Double-Click Batch File (Easiest)**

1. **Double-click:** `START_BACKEND_SIMPLE.bat`
2. Wait for the server to start (you'll see "Application startup complete")
3. **Open your browser** and go to: **http://localhost:8000/docs**

---

### **Method 2: Manual Command**

```powershell
cd backend
python -m uvicorn main:app --reload --port 8000
```

Then open: **http://localhost:8000/docs**

---

## What You'll See

The Swagger UI page shows:
- ✅ All API endpoints (trades, positions, models, analytics, lstm, dbms)
- ✅ Request/Response schemas
- ✅ "Try it out" functionality to test APIs
- ✅ Model definitions (AnalyticsResponse, ModelResponse, etc.)

---

## Troubleshooting

### **Port 8000 Already in Use**

```powershell
# Find what's using port 8000
netstat -ano | findstr :8000

# Kill the process (replace <PID> with actual number)
taskkill /PID <PID> /F
```

### **Module Not Found Error**

```powershell
cd backend
pip install -r requirements.txt
```

### **Database Connection Error**

The server will still start, but database features won't work. You can:
1. Install PostgreSQL and MongoDB, OR
2. Just view the API docs (they work without databases)

---

## Alternative Documentation

- **Swagger UI**: http://localhost:8000/docs (Interactive)
- **ReDoc**: http://localhost:8000/redoc (Alternative format)
- **OpenAPI JSON**: http://localhost:8000/openapi.json (Raw JSON)

---

## Quick Test

After starting the server, test if it's working:

```powershell
curl http://localhost:8000/health
```

Should return: `{"status":"healthy","database":"connected"}`

---

**The server is now running! Open http://localhost:8000/docs in your browser** 🚀

