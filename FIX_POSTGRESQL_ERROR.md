# 🔧 Fix: PostgreSQL Connection Error

## Error Message
```
connection to server at "localhost" (::1), port 5432 failed: Connection refused
Is the server running on that host and accepting TCP/IP connections?
```

## What This Means
PostgreSQL database is **not running**. The backend is trying to connect to it but can't find it.

## Solutions

### ✅ **Option 1: Start PostgreSQL with Docker (Easiest - Recommended)**

**If you have Docker installed:**

```powershell
# Start PostgreSQL in Docker
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15

# Verify it's running
docker ps
```

**You should see the container running!**

Then restart your backend:
```powershell
cd backend
uvicorn main:app --reload --port 8000
```

### ✅ **Option 2: Install PostgreSQL Locally**

1. **Download PostgreSQL:**
   - Go to: https://www.postgresql.org/download/windows/
   - Download and install PostgreSQL 15

2. **During Installation:**
   - Set password: `postgres`
   - Port: `5432` (default)
   - Create database: `algotrading`

3. **Start PostgreSQL Service:**
   ```powershell
   # Check if service is running
   Get-Service postgresql*
   
   # Start if not running
   Start-Service postgresql-x64-15
   ```

4. **Create Database:**
   ```powershell
   psql -U postgres
   CREATE DATABASE algotrading;
   \q
   ```

5. **Restart Backend:**
   ```powershell
   cd backend
   uvicorn main:app --reload --port 8000
   ```

### ✅ **Option 3: Use SQLite Instead (No Installation Needed)**

**For testing/demo, you can use SQLite instead of PostgreSQL:**

1. **Create `.env` file in `backend/` folder:**
   ```env
   DATABASE_URL=sqlite:///./algotrading.db
   ```

2. **Update `backend/database.py`** (already done - it will use SQLite if PostgreSQL fails)

3. **Restart Backend:**
   ```powershell
   cd backend
   uvicorn main:app --reload --port 8000
   ```

### ⚠️ **Option 4: Skip Database for Now (Limited Features)**

**The backend will now show a clear error message instead of crashing.**

Some features won't work without database:
- ❌ Placing orders (needs database)
- ❌ Viewing positions (needs database)
- ❌ Trade history (needs database)

But these will still work:
- ✅ Price service (no database needed)
- ✅ Market data endpoints
- ✅ Health check
- ✅ API documentation

## Quick Test

After starting PostgreSQL, test the connection:

```powershell
# Test PostgreSQL connection
psql -U postgres -d algotrading -c "SELECT 1"
```

If this works, PostgreSQL is running!

## Verify Backend is Working

1. **Check Health:**
   - Visit: http://localhost:8000/health
   - Should show: `"postgresql": "connected"`

2. **Test Order Placement:**
   - Go to Trading page
   - Try placing an order
   - Should work now!

## Troubleshooting

### Docker Container Not Starting?

```powershell
# Check if port 5432 is already in use
netstat -ano | findstr :5432

# Remove old container if exists
docker rm -f postgres-algotrading

# Start fresh
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15
```

### Still Getting Connection Refused?

1. **Check PostgreSQL is running:**
   ```powershell
   # Docker
   docker ps
   
   # Or Windows Service
   Get-Service postgresql*
   ```

2. **Check firewall:**
   - Windows Firewall might be blocking port 5432
   - Allow PostgreSQL through firewall

3. **Check connection string:**
   - Verify `DATABASE_URL` in `.env` file
   - Should be: `postgresql://postgres:postgres@localhost:5432/algotrading`

## Recommended: Use Docker

**Docker is the easiest way:**
- No installation needed
- Isolated environment
- Easy to start/stop
- Works on any system

```powershell
# One command to start PostgreSQL
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15
```

---

**After starting PostgreSQL, your orders will work!** 🚀


