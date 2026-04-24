@echo off
echo ========================================
echo   Starting PostgreSQL Database
echo ========================================
echo.

echo Checking if Docker is installed...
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
echo Starting PostgreSQL container...
docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15

if errorlevel 1 (
    echo.
    echo Container might already exist. Trying to start existing container...
    docker start postgres-algotrading
)

echo.
echo ========================================
echo   PostgreSQL is starting...
echo   Wait 5-10 seconds, then start backend
echo ========================================
echo.
echo To verify it's running:
echo   docker ps
echo.
pause

