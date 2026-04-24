# 🔧 Fix: localhost:3001 Not Working

## Issue

You're trying to access `localhost:3001` but the frontend is running on port **3000** by default.

## Solutions

### **Option 1: Use Port 3000 (Default)**

**Access the frontend at:**
- http://localhost:3000
- http://localhost:3000/dashboard

**This is the default port Next.js uses.**

---

### **Option 2: Start Frontend on Port 3001**

**If you need port 3001 specifically:**

```powershell
npm run dev:3001
```

**OR:**

```powershell
next dev -p 3001
```

**Then access:** http://localhost:3001

---

### **Option 3: Kill Process on Port 3000 and Restart**

**If port 3000 is blocked:**

```powershell
# Find process using port 3000
netstat -ano | findstr :3000

# Kill the process (replace <PID> with actual number)
taskkill /PID <PID> /F

# Then start frontend
npm run dev
```

---

## Quick Fix

**Double-click:** `START_FRONTEND.bat`

This script will:
- Check if port 3000 is available
- Offer to kill existing process or use port 3001
- Start the frontend server

---

## Verify Frontend is Running

**Check if Next.js is running:**
```powershell
netstat -ano | findstr :3000
```

**Should show:**
```
TCP    0.0.0.0:3000           0.0.0.0:0              LISTENING
```

---

## Access URLs

**Default (Port 3000):**
- Frontend: http://localhost:3000
- Dashboard: http://localhost:3000/dashboard
- Analytics: http://localhost:3000/dashboard/analytics
- DBMS: http://localhost:3000/dashboard/dbms

**If using Port 3001:**
- Frontend: http://localhost:3001
- Dashboard: http://localhost:3001/dashboard
- Analytics: http://localhost:3001/dashboard/analytics
- DBMS: http://localhost:3001/dashboard/dbms

---

## Troubleshooting

### **Port Already in Use:**
```powershell
# Find and kill process
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

### **Frontend Not Starting:**
```powershell
# Make sure you're in project root
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# Install dependencies (if needed)
npm install

# Start server
npm run dev
```

### **Still Not Working:**
1. Check if Node.js is installed: `node --version`
2. Check if npm is installed: `npm --version`
3. Try clearing cache: `npm cache clean --force`
4. Reinstall dependencies: `rm -rf node_modules && npm install`

---

**The frontend runs on port 3000 by default. Use http://localhost:3000** 🚀



