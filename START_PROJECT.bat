@echo off
echo ========================================
echo   Algo Trading Project - Quick Start
echo ========================================
echo.

echo [1/3] Starting Backend (FastAPI)...
start "Backend Server" cmd /k "cd backend && uvicorn main:app --reload --port 8000"

timeout /t 3 /nobreak >nul

echo [2/3] Starting Frontend (Next.js)...
start "Frontend Server" cmd /k "npm run dev"

timeout /t 3 /nobreak >nul

echo [3/3] Opening browser...
timeout /t 5 /nobreak >nul
start http://localhost:3000

echo.
echo ========================================
echo   Project Started Successfully!
echo ========================================
echo.
echo Frontend: http://localhost:3000
echo Backend API: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo DBMS Page: http://localhost:3000/dashboard/dbms
echo.
echo Press any key to exit...
pause >nul

