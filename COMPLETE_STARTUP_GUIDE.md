# 🚀 Complete Startup Guide - All Components

## Step-by-Step: Start Everything

### **Step 1: Start PostgreSQL Database**

**Option A: Using Docker (Recommended - Easiest)**

1. **Check if Docker is installed:**
```powershell
docker --version
```

2. **If Docker is NOT installed:**
   - Download Docker Desktop: https://www.docker.com/products/docker-desktop
   - Install and restart your computer
   - Make sure Docker Desktop is running (you'll see a Docker icon in system tray)

3. **Start PostgreSQL:**
```powershell
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15
```

**OR double-click:** `START_POSTGRES.bat`

4. **Verify it's running:**
```powershell
docker ps
```
You should see `postgres-algotrading` in the list.

---

**Option B: Install PostgreSQL Locally**

1. **Download PostgreSQL:**
   - Go to: https://www.postgresql.org/download/windows/
   - Download and install PostgreSQL 15 or later
   - During installation, remember the password you set (default: `postgres`)

2. **Start PostgreSQL Service:**
   - Open Services (Win+R, type `services.msc`)
   - Find "postgresql-x64-15" (or similar)
   - Right-click → Start

3. **Update connection string** in `backend/database.py` if needed:
```python
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:YOUR_PASSWORD@localhost:5432/algotrading"
```

---

### **Step 2: Start MongoDB Database**

**Option A: Using Docker (Recommended)**

1. **Start MongoDB:**
```powershell
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:7
```

2. **Verify it's running:**
```powershell
docker ps
```
You should see `mongodb-algotrading` in the list.

---

**Option B: Install MongoDB Locally**

1. **Download MongoDB:**
   - Go to: https://www.mongodb.com/try/download/community
   - Download MongoDB Community Server for Windows
   - Install with default settings

2. **Start MongoDB Service:**
   - Open Services (Win+R, type `services.msc`)
   - Find "MongoDB" service
   - Right-click → Start

---

### **Step 3: Initialize Database Tables**

**After PostgreSQL is running, create the tables:**

```powershell
cd backend
python -c "from database import init_sql_db; init_sql_db(); print('✓ Database tables created!')"
```

---

### **Step 4: Start Backend Server (FastAPI)**

**Open a NEW terminal/PowerShell window:**

```powershell
cd backend
uvicorn main:app --reload --port 8000
```

**OR double-click:** `START_BACKEND_SIMPLE.bat`

**You should see:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

**Access:**
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

---

### **Step 5: Start Frontend Server (Next.js)**

**Open ANOTHER NEW terminal/PowerShell window:**

```powershell
npm run dev
```

**You should see:**
```
✓ Ready in 2.5s
○ Local:        http://localhost:3000
```

**Access:**
- Frontend: http://localhost:3000
- Dashboard: http://localhost:3000/dashboard
- DBMS Page: http://localhost:3000/dashboard/dbms

---

## 📋 Quick Reference: What to Open

### **Terminal Windows Needed:**

1. **Terminal 1: Backend (FastAPI)**
   ```powershell
   cd backend
   uvicorn main:app --reload --port 8000
   ```

2. **Terminal 2: Frontend (Next.js)**
   ```powershell
   npm run dev
   ```

### **Applications/Docker Containers:**

1. **Docker Desktop** (if using Docker)
   - Make sure Docker Desktop is running
   - Check system tray for Docker icon

2. **PostgreSQL** (via Docker or Service)
   - Docker: `docker ps` should show `postgres-algotrading`
   - Service: Check Windows Services

3. **MongoDB** (via Docker or Service)
   - Docker: `docker ps` should show `mongodb-algotrading`
   - Service: Check Windows Services

---

## 🎯 All-in-One Startup Scripts

### **Option 1: Manual (Recommended for Learning)**

1. Start PostgreSQL: `START_POSTGRES.bat` or Docker command
2. Start MongoDB: Docker command
3. Start Backend: `START_BACKEND_SIMPLE.bat`
4. Start Frontend: `npm run dev` (in project root)

### **Option 2: Quick Start (All at Once)**

I can create a master script that starts everything. For now, use the individual scripts.

---

## ✅ Verification Checklist

After starting everything, verify:

- [ ] PostgreSQL is running (port 5432)
  ```powershell
  docker ps | findstr postgres
  # OR
  netstat -ano | findstr :5432
  ```

- [ ] MongoDB is running (port 27017)
  ```powershell
  docker ps | findstr mongo
  # OR
  netstat -ano | findstr :27017
  ```

- [ ] Backend is running (port 8000)
  - Open: http://localhost:8000/health
  - Should show: `{"status": "healthy", "database": "connected"}`

- [ ] Frontend is running (port 3000)
  - Open: http://localhost:3000
  - Should show login page

---

## 🔧 Troubleshooting

### **Docker Not Starting**

```powershell
# Check if Docker Desktop is running
# Look for Docker icon in system tray
# If not running, start Docker Desktop application
```

### **Port Already in Use**

```powershell
# Find process using port
netstat -ano | findstr :5432  # PostgreSQL
netstat -ano | findstr :27017  # MongoDB
netstat -ano | findstr :8000   # Backend
netstat -ano | findstr :3000   # Frontend

# Kill process (replace <PID>)
taskkill /PID <PID> /F
```

### **Database Connection Failed**

1. **Check if databases are running:**
```powershell
docker ps
```

2. **Check connection string** in `backend/database.py`

3. **Test PostgreSQL connection:**
```powershell
docker exec -it postgres-algotrading psql -U postgres -d algotrading -c "SELECT 1;"
```

---

## 📊 What Each Component Does

| Component | Port | Purpose | Required? |
|-----------|------|---------|-----------|
| PostgreSQL | 5432 | SQL database (BCNF normalized) | For database features |
| MongoDB | 27017 | NoSQL database (time-series) | For time-series data |
| Backend (FastAPI) | 8000 | API server | **Required** |
| Frontend (Next.js) | 3000 | Web interface | **Required** |

---

## 🎉 You're Ready!

Once everything is running:

1. **View API Documentation:** http://localhost:8000/docs
2. **Access Frontend:** http://localhost:3000
3. **Use DBMS Page:** http://localhost:3000/dashboard/dbms

**All components are now running!** 🚀

