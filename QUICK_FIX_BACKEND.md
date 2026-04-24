# 🚨 Quick Fix: Backend Connection Issue

## The Problem
Error: "Cannot connect to backend. Please make sure the backend server is running on port 8000."

## The Solution

### Step 1: Start the Backend Server

**Open a new terminal/PowerShell window and run:**

```powershell
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**OR use the batch file:**
```powershell
START_BACKEND_FIXED.bat
```

### Step 2: Verify Backend is Running

**Open in browser:**
- http://localhost:8000/health

**You should see:**
```json
{
  "status": "healthy",
  "api_version": "1.0.0",
  "postgresql": "disconnected",
  "mongodb": "disconnected",
  "api_docs": "/docs"
}
```

**If you see this, backend is working!** ✅

### Step 3: Test the Connection

**In browser console (F12):**
```javascript
fetch('http://localhost:8000/health')
  .then(r => r.json())
  .then(console.log)
```

### Step 4: Try Buying/Selling Again

Now go back to the trading page and try placing an order. It should work!

## Common Issues

### Issue: "Port 8000 already in use"
**Solution:**
```powershell
# Find what's using port 8000
netstat -ano | findstr :8000

# Kill the process, or use different port:
uvicorn main:app --reload --port 8001
# Then update lib/api.ts: const API_BASE_URL = 'http://localhost:8001'
```

### Issue: "Module not found"
**Solution:**
```powershell
cd backend
pip install -r requirements.txt
```

### Issue: Backend starts but still can't connect
**Check:**
1. Browser console (F12) for CORS errors
2. Backend terminal for error messages
3. Firewall settings
4. Try: http://127.0.0.1:8000/health instead of localhost

## What I Fixed

1. ✅ **Better CORS**: Now allows all origins
2. ✅ **Better Error Messages**: More helpful connection errors
3. ✅ **Health Check**: Tests backend before placing orders
4. ✅ **Timeout Handling**: 10 second timeout with clear errors

---

**Keep the backend terminal open while using the app!** 🚀

