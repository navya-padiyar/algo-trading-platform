# 🪟 Windows Setup Guide - Step by Step

## 🎯 **What You Need**

You're missing:
- ❌ Docker (optional - for easy database setup)
- ❌ PostgreSQL (required for SQL database)
- ❌ MongoDB (required for NoSQL database)

---

## 📋 **Option 1: Use Docker (Easiest - Recommended)**

### **Step 1: Install Docker Desktop for Windows**

1. **Download Docker Desktop:**
   - Go to: https://www.docker.com/products/docker-desktop/
   - Download "Docker Desktop for Windows"
   - Install it (requires Windows 10/11 Pro or Enterprise, or WSL2)

2. **Start Docker Desktop:**
   - Open Docker Desktop application
   - Wait for it to start (whale icon in system tray)

3. **Verify Docker is running:**
   ```powershell
   docker --version
   ```
   Should show: `Docker version XX.XX.X`

### **Step 2: Start PostgreSQL Container**

```powershell
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15
```

**Verify it's running:**
```powershell
docker ps
```
You should see `postgres-algotrading` in the list.

### **Step 3: Start MongoDB Container**

```powershell
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:7
```

**Verify it's running:**
```powershell
docker ps
```
You should see both `postgres-algotrading` and `mongodb-algotrading`.

---

## 📋 **Option 2: Install PostgreSQL & MongoDB Locally (No Docker)**

### **Step 1: Install PostgreSQL**

1. **Download PostgreSQL:**
   - Go to: https://www.postgresql.org/download/windows/
   - Download PostgreSQL 15 installer
   - Run installer

2. **During Installation:**
   - Set password: `postgres` (or remember your password)
   - Port: `5432` (default)
   - Complete installation

3. **Verify Installation:**
   ```powershell
   psql --version
   ```

4. **Create Database:**
   ```powershell
   # Open PostgreSQL command line
   psql -U postgres
   
   # In psql prompt, type:
   CREATE DATABASE algotrading;
   \q
   ```

### **Step 2: Install MongoDB**

1. **Download MongoDB:**
   - Go to: https://www.mongodb.com/try/download/community
   - Download MongoDB Community Server for Windows
   - Run installer

2. **During Installation:**
   - Choose "Complete" installation
   - Install as Windows Service (recommended)
   - Complete installation

3. **Verify Installation:**
   ```powershell
   mongod --version
   ```

4. **Start MongoDB Service:**
   - MongoDB should start automatically as a service
   - Or manually: Open Services → Start "MongoDB" service

---

## 🚀 **Backend Setup (After Databases are Ready)**

### **Step 1: Navigate to Backend Folder**

```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project\backend"
```

### **Step 2: Create Virtual Environment**

```powershell
python -m venv venv
```

### **Step 3: Activate Virtual Environment**

**Windows PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows CMD:**
```cmd
venv\Scripts\activate.bat
```

**Git Bash:**
```bash
source venv/Scripts/activate
```

### **Step 4: Install Python Dependencies**

```powershell
pip install -r requirements.txt
```

### **Step 5: Create Environment File**

Create `.env` file in `backend/` folder:

```powershell
# Copy example file
copy .env.example .env

# Or create manually
notepad .env
```

**Edit `.env` file:**
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/algotrading
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=algotrading_ts
FRONTEND_ORIGIN=http://localhost:3000
DEBUG=false
```

**Note:** If you set a different PostgreSQL password, change `postgres:postgres` to `postgres:YOUR_PASSWORD`

### **Step 6: Initialize Database Tables**

```powershell
python -c "from database import init_sql_db; init_sql_db()"
```

### **Step 7: Start Backend Server**

```powershell
uvicorn main:app --reload --port 8000
```

**You should see:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

### **Step 8: Verify Backend is Working**

Open browser:
- **Health Check**: http://localhost:8000/health
- **API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## ✅ **Quick Verification Checklist**

After setup, verify everything:

```powershell
# 1. Check databases are running
docker ps  # If using Docker
# OR
# Check PostgreSQL service is running
# Check MongoDB service is running

# 2. Check backend can connect
cd backend
python -c "from database import engine; print('Database connection OK')"

# 3. Check backend starts
uvicorn main:app --reload --port 8000
```

---

## 🐛 **Common Issues & Fixes**

### **Issue 1: Docker not found**
**Solution:** Install Docker Desktop from https://www.docker.com/products/docker-desktop/

### **Issue 2: PostgreSQL connection refused**
**Solution:** 
- Check PostgreSQL is running: `docker ps` (if Docker) or check Windows Services
- Verify port 5432 is not blocked by firewall
- Check password in `.env` matches PostgreSQL password

### **Issue 3: MongoDB connection refused**
**Solution:**
- Check MongoDB is running: `docker ps` (if Docker) or check Windows Services
- Verify port 27017 is not blocked by firewall

### **Issue 4: Module not found errors**
**Solution:**
```powershell
cd backend
.\venv\Scripts\activate
pip install -r requirements.txt
```

### **Issue 5: Port already in use**
**Solution:**
- Change port in uvicorn command: `uvicorn main:app --reload --port 8001`
- Or stop other services using port 8000

---

## 📝 **Complete Command Sequence**

**For Docker (Easiest):**

```powershell
# 1. Install Docker Desktop (download from website first)

# 2. Start databases
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:7

# 3. Setup backend
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project\backend"
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 4. Create .env file (copy from .env.example and edit)

# 5. Initialize database
python -c "from database import init_sql_db; init_sql_db()"

# 6. Start backend
uvicorn main:app --reload --port 8000
```

**For Local Installation:**

```powershell
# 1. Install PostgreSQL and MongoDB (download from websites)

# 2. Create PostgreSQL database
psql -U postgres
CREATE DATABASE algotrading;
\q

# 3. Setup backend (same as Docker steps 3-6)
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project\backend"
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
# Create .env file
python -c "from database import init_sql_db; init_sql_db()"
uvicorn main:app --reload --port 8000
```

---

## 🎯 **Recommended: Use Docker**

**Why Docker?**
- ✅ Easy setup (one command per database)
- ✅ No local installation needed
- ✅ Easy to remove (just delete containers)
- ✅ Consistent across different machines

**Install Docker Desktop first, then follow Option 1 steps!**

---

**Follow these steps in order, and you'll have the backend running!** 🚀


