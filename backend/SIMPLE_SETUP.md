# 🎯 Simple Setup Guide - What to Do Right Now

## ⚠️ **Important: Databases are OPTIONAL!**

Your project **already works** without databases! The backend is an **enhancement**.

---

## 🚀 **Quick Decision Tree**

### **Q: Do you want to set up databases RIGHT NOW?**
- **NO** → Skip to "Use File System (Current Method)" below
- **YES** → Follow "Setup Databases" below

---

## 📁 **Option 1: Use File System (Current Method - Works Now!)**

**Your current system works perfectly:**

```powershell
# 1. Run XGBoost
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"
python xgboost_portfolio.py --top_k 20

# 2. Compare vs QQQ
python compare_vs_nasdaq.py

# 3. Export JSONs
python export_jsons.py

# 4. Run LSTM
python run_lstm_direct.py
python export_jsons.py

# 5. Start Frontend
npm run dev
```

**View Results:**
- Analytics: http://localhost:3000/dashboard/analytics
- Models: http://localhost:3000/dashboard/models
- Trading: http://localhost:3000/dashboard/trading

**✅ This works without any database setup!**

---

## 🗄️ **Option 2: Setup Databases (For Backend API)**

### **Step 1: Install Docker Desktop**

1. Go to: https://www.docker.com/products/docker-desktop/
2. Download "Docker Desktop for Windows"
3. Install it
4. Start Docker Desktop (wait for it to fully start)

### **Step 2: Start Databases**

Open **PowerShell** (as Administrator if needed):

```powershell
# Start PostgreSQL
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15

# Start MongoDB
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:7

# Verify they're running
docker ps
```

**You should see both containers running!**

### **Step 3: Setup Backend**

```powershell
# Navigate to backend folder
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project\backend"

# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### **Step 4: Create .env File**

Create file: `backend/.env`

**Content:**
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/algotrading
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=algotrading_ts
FRONTEND_ORIGIN=http://localhost:3000
DEBUG=false
```

### **Step 5: Initialize Database**

```powershell
# Make sure you're in backend folder with venv activated
python -c "from database import init_sql_db; init_sql_db()"
```

**Should see:** Tables created successfully

### **Step 6: Start Backend**

```powershell
uvicorn main:app --reload --port 8000
```

**Should see:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### **Step 7: Verify**

Open browser:
- http://localhost:8000/health (should show `{"status": "healthy"}`)
- http://localhost:8000/docs (API documentation)

---

## ✅ **What You Should Do RIGHT NOW**

**Recommendation:**

1. **First:** Use Option 1 (File System) to see your project working
2. **Later:** Set up databases (Option 2) if you want backend API features

**The databases are NOT required for your project to work!**

---

## 🎯 **Summary**

| Task | Required? | Status |
|------|-----------|--------|
| Run XGBoost | ✅ Yes | Works now |
| Run LSTM | ✅ Yes | Works now |
| View Frontend | ✅ Yes | Works now |
| Setup Databases | ❌ Optional | Only if you want backend API |
| Setup Backend | ❌ Optional | Only if you want backend API |

---

## 📝 **Complete Commands (File System Only)**

```powershell
# This is all you need to run your project:
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"
python xgboost_portfolio.py --top_k 20
python compare_vs_nasdaq.py
python export_jsons.py
python run_lstm_direct.py
python export_jsons.py
npm run dev
```

**That's it! No databases needed!** 🎉

---

**Start with the file system approach - it works right now!** 🚀


