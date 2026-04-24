@echo off
echo ========================================
echo   Starting All Components
echo ========================================
echo.

echo [1/4] Starting PostgreSQL...
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15 2>nul
if errorlevel 1 (
    echo   PostgreSQL container already exists, starting it...
    docker start postgres-algotrading 2>nul
)
echo   ✓ PostgreSQL starting...

timeout /t 3 /nobreak >nul

echo.
echo [2/4] Starting MongoDB...
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:7 2>nul
if errorlevel 1 (
    echo   MongoDB container already exists, starting it...
    docker start mongodb-algotrading 2>nul
)
echo   ✓ MongoDB starting...

timeout /t 3 /nobreak >nul

echo.
echo [3/4] Starting Backend Server...
start "Backend Server" cmd /k "cd backend && uvicorn main:app --reload --port 8000"

timeout /t 5 /nobreak >nul

echo.
echo [4/4] Starting Frontend Server...
start "Frontend Server" cmd /k "npm run dev"

timeout /t 5 /nobreak >nul

echo.
echo ========================================
echo   All Components Started!
echo ========================================
echo.
echo Waiting 10 seconds for servers to start...
timeout /t 10 /nobreak >nul

echo.
echo Opening browser...
start http://localhost:3000
start http://localhost:8000/docs

echo.
echo ========================================
echo   Access Points:
echo ========================================
echo   Frontend:     http://localhost:3000
echo   Backend API:  http://localhost:8000
echo   API Docs:     http://localhost:8000/docs
echo   DBMS Page:    http://localhost:3000/dashboard/dbms
echo.
echo   Press any key to exit...
pause >nul

