# 🚀 Quick Start Guide

## One-Click Start (Windows)

**Double-click:** `START_PROJECT.bat`

This will:
1. Start the backend server (port 8000)
2. Start the frontend server (port 3000)
3. Open your browser automatically

---

## Manual Start

### **Terminal 1: Backend**
```powershell
cd backend
uvicorn main:app --reload --port 8000
```

### **Terminal 2: Frontend**
```powershell
npm run dev
```

---

## Access Points

- **Frontend Dashboard**: http://localhost:3000/dashboard
- **DBMS Component**: http://localhost:3000/dashboard/dbms
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

---

## Fix: `npm start` Not Working

**Problem:** `npm start` requires the project to be built first.

**Solution:**
```powershell
# Build the project first
npm run build

# Then start
npm start
```

**OR use development mode (recommended):**
```powershell
npm run dev
```

---

## DBMS Component Features

The DBMS page (`/dashboard/dbms`) includes:

1. **SQL Queries Tab**
   - 8 predefined SQL queries
   - Execute queries with one click
   - View results in table format

2. **Database Schema Tab**
   - Complete BCNF-normalized schema
   - Table and column documentation
   - Foreign key relationships

3. **Custom Query Tab**
   - Execute custom SQL queries
   - SELECT queries only (for security)
   - Real-time results

---

## Database Setup

### **Using Docker (Recommended):**

```powershell
# PostgreSQL
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15

# MongoDB
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:7
```

### **Initialize Database Tables:**

```powershell
cd backend
python -c "from database import init_sql_db; init_sql_db(); print('Database initialized!')"
```

---

## Troubleshooting

### **Port Already in Use:**
```powershell
# Find and kill process on port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Find and kill process on port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### **Backend Not Starting:**
- Check if PostgreSQL is running
- Verify database connection in `backend/database.py`
- Check if port 8000 is available

### **Frontend Not Starting:**
- Run `npm install` first
- Check if port 3000 is available
- Use `npm run dev` instead of `npm start`

---

## Complete Commands Reference

See `EXECUTE_PROJECT_COMMANDS.md` for detailed step-by-step instructions.

---

**Ready to go!** 🎉
