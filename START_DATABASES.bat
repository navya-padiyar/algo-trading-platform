@echo off
echo ========================================
echo   Starting Databases (PostgreSQL + MongoDB)
echo ========================================
echo.

echo Checking Docker...
docker --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker is not installed!
    echo.
    echo Please install Docker Desktop from:
    echo https://www.docker.com/products/docker-desktop
    echo.
    pause
    exit /b 1
)

echo.
echo [1/2] Starting PostgreSQL...
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15 2>nul
if errorlevel 1 (
    echo   Container exists, starting it...
    docker start postgres-algotrading 2>nul
    if errorlevel 1 (
        echo   Container already running!
    ) else (
        echo   ✓ PostgreSQL started!
    )
) else (
    echo   ✓ PostgreSQL container created and started!
)

timeout /t 2 /nobreak >nul

echo.
echo [2/2] Starting MongoDB...
docker run -d --name mongodb-algotrading -p 27017:27017 mongo:7 2>nul
if errorlevel 1 (
    echo   Container exists, starting it...
    docker start mongodb-algotrading 2>nul
    if errorlevel 1 (
        echo   Container already running!
    ) else (
        echo   ✓ MongoDB started!
    )
) else (
    echo   ✓ MongoDB container created and started!
)

echo.
echo ========================================
echo   Databases Started!
echo ========================================
echo.
echo Verifying...
timeout /t 3 /nobreak >nul
docker ps --filter "name=postgres-algotrading" --filter "name=mongodb-algotrading" --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

echo.
echo Next steps:
echo   1. Initialize database tables:
echo      cd backend
echo      python -c "from database import init_sql_db; init_sql_db()"
echo.
echo   2. Start backend server:
echo      cd backend
echo      uvicorn main:app --reload --port 8000
echo.
echo   3. Start frontend:
echo      npm run dev
echo.
pause

