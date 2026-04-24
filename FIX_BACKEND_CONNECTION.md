# 🔧 Fix Backend Connection Issue

## Problem
Getting error: "Cannot connect to backend. Please make sure the backend server is running on port 8000."

## Solution Steps

### Step 1: Start Backend Server

**Option A: Using Batch File (Windows)**
```powershell
# Double-click or run:
START_BACKEND_FIXED.bat
```

**Option B: Manual Start**
```powershell
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Option C: Using Python**
```powershell
cd backend
python main.py
```

### Step 2: Verify Backend is Running

Open in browser:
- **Health Check**: http://localhost:8000/health
- **API Docs**: http://localhost:8000/docs

Or test with Python:
```powershell
python test_backend_connection.py
```

### Step 3: Check for Common Issues

#### Issue 1: Port 8000 Already in Use
```powershell
# Check what's using port 8000
netstat -ano | findstr :8000

# Kill the process if needed, or use different port
# Update API_BASE_URL in lib/api.ts to match
```

#### Issue 2: Database Connection Errors
The backend will still run even if databases are not connected. It will show warnings but continue.

#### Issue 3: CORS Issues
CORS is now configured to allow all origins in development. If you still see CORS errors:
1. Check browser console for specific error
2. Verify backend is running
3. Check firewall settings

### Step 4: Test the Connection

**In Browser Console (F12):**
```javascript
fetch('http://localhost:8000/health')
  .then(r => r.json())
  .then(console.log)
  .catch(console.error)
```

**Expected Response:**
```json
{
  "status": "healthy",
  "database": "connected" or "disconnected",
  "api_docs": "/docs"
}
```

## Quick Fixes Applied

1. ✅ **Enhanced CORS**: Now allows all origins in development
2. ✅ **Better Error Messages**: More helpful connection error messages
3. ✅ **Request Timeout**: 10 second timeout with clear error messages
4. ✅ **Connection Testing**: Added test script to verify backend

## Troubleshooting

### Backend Won't Start

**Error: "Module not found"**
```powershell
cd backend
pip install -r requirements.txt
```

**Error: "Port already in use"**
```powershell
# Use different port
uvicorn main:app --reload --port 8001

# Then update lib/api.ts:
# const API_BASE_URL = 'http://localhost:8001'
```

**Error: "Database connection failed"**
- This is OK! Backend will still run
- API will work, just database features won't
- To fix: Start PostgreSQL and MongoDB

### Frontend Can't Connect

**Check Backend URL:**
- Verify `API_BASE_URL` in `lib/api.ts`
- Default: `http://localhost:8000`
- Make sure it matches backend port

**Check Browser Console:**
- Open DevTools (F12)
- Look for CORS errors
- Look for network errors

**Test Direct Connection:**
```powershell
# In PowerShell
Invoke-WebRequest -Uri "http://localhost:8000/health" -Method GET
```

## Verification Checklist

- [ ] Backend server is running (check terminal output)
- [ ] http://localhost:8000/health returns JSON
- [ ] http://localhost:8000/docs opens API documentation
- [ ] No errors in backend terminal
- [ ] Frontend can fetch from backend (check browser Network tab)
- [ ] CORS headers are present in response

## Still Not Working?

1. **Check Backend Logs**: Look at terminal where backend is running
2. **Check Browser Console**: F12 → Console tab for errors
3. **Check Network Tab**: F12 → Network tab → Look for failed requests
4. **Test with curl/Postman**: Verify backend responds independently

---

**Once backend is running, buy/sell should work!** 🚀

