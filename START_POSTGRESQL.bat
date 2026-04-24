@echo off
echo ========================================
echo Starting PostgreSQL with Docker
echo ========================================
echo.

REM Check if Docker is running
docker ps >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker is not running!
    echo Please start Docker Desktop first.
    pause
    exit /b 1
)

echo Checking if PostgreSQL container already exists...
docker ps -a --filter "name=postgres-algotrading" --format "{{.Names}}" | findstr /C:"postgres-algotrading" >nul
if %errorlevel% == 0 (
    echo Container exists. Starting it...
    docker start postgres-algotrading
) else (
    echo Creating new PostgreSQL container...
    docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15
)

echo.
echo Waiting for PostgreSQL to start...
timeout /t 5 /nobreak >nul

echo.
echo Verifying PostgreSQL is running...
docker ps --filter "name=postgres-algotrading" --format "{{.Names}}"

echo.
echo ========================================
echo PostgreSQL is ready!
echo ========================================
echo.
echo Connection details:
echo   Host: localhost
echo   Port: 5432
echo   Database: algotrading
echo   Username: postgres
echo   Password: postgres
echo.
echo You can now start the backend:
echo   cd backend
echo   uvicorn main:app --reload --port 8000
echo.
pause


