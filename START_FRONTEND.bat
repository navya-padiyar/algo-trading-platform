@echo off
echo ========================================
echo   Starting Frontend (Next.js)
echo ========================================
echo.

echo Checking if port 3000 is available...
netstat -ano | findstr :3000 >nul
if not errorlevel 1 (
    echo WARNING: Port 3000 is already in use!
    echo.
    echo Options:
    echo   1. Kill the existing process
    echo   2. Use a different port (3001)
    echo.
    choice /C 12 /M "Choose option"
    if errorlevel 2 (
        echo Starting on port 3001...
        set PORT=3001
        set NEXT_PORT=3001
    ) else (
        echo Killing process on port 3000...
        for /f "tokens=5" %%a in ('netstat -ano ^| findstr :3000 ^| findstr LISTENING') do (
            taskkill /PID %%a /F >nul 2>&1
        )
        timeout /t 2 /nobreak >nul
        set PORT=3000
        set NEXT_PORT=3000
    )
) else (
    set PORT=3000
    set NEXT_PORT=3000
)

echo.
echo Starting Next.js on port %NEXT_PORT%...
echo.

if "%NEXT_PORT%"=="3001" (
    set PORT=3001 next dev -p 3001
    npm run dev -- -p 3001
) else (
    npm run dev
)

pause



