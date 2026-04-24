# ⚡ Quick Start - Windows (Choose Your Path)

## 🎯 **You Have 3 Options:**

### **Option A: Use Docker (Easiest - 5 minutes)**
### **Option B: Install Databases Locally (15-20 minutes)**
### **Option C: Skip Databases for Now (Use File-Based System)**

---

## 🐳 **Option A: Docker Setup (Recommended)**

### **1. Install Docker Desktop**
- Download: https://www.docker.com/products/docker-desktop/
- Install and start Docker Desktop

### **2. Start Databases (Copy-Paste These)**
```powershell
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:7
```

### **3. Setup Backend**
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### **4. Create .env File**
Create `backend/.env`:
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/algotrading
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=algotrading_ts
FRONTEND_ORIGIN=http://localhost:3000
DEBUG=false
```

### **5. Initialize & Start**
```powershell
python -c "from database import init_sql_db; init_sql_db()"
uvicorn main:app --reload --port 8000
```

**Done!** Visit http://localhost:8000/docs

---

## 💾 **Option B: Local Installation**

### **1. Install PostgreSQL**
- Download: https://www.postgresql.org/download/windows/
- Install with password: `postgres`
- Create database: `psql -U postgres` → `CREATE DATABASE algotrading;`

### **2. Install MongoDB**
- Download: https://www.mongodb.com/try/download/community
- Install (runs as Windows service)

### **3. Setup Backend** (Same as Option A, steps 3-5)

---

## 📁 **Option C: Skip Databases (Use Existing File System)**

**Your current system works without databases!**

The backend is **optional**. Your current workflow:
```
Python Scripts → CSV → export_jsons.py → JSON → Frontend
```

**Works perfectly!** Databases are only needed if you want:
- Transaction logging
- Account management
- API endpoints for trades

**For now, you can:**
1. ✅ Run XGBoost: `python xgboost_portfolio.py --top_k 20`
2. ✅ Run LSTM: `python run_lstm_direct.py`
3. ✅ View in Frontend: `npm run dev`

**Databases are optional enhancement!**

---

## 🎯 **What Should You Do?**

**If you want the full backend:**
→ **Choose Option A (Docker)** - Easiest!

**If Docker doesn't work:**
→ **Choose Option B (Local Install)**

**If you just want to see results:**
→ **Choose Option C** - Skip databases, use file system!

---

**Recommendation: Start with Option C to see results, then add databases later!** 🚀


