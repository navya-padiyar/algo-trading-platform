@echo off
echo ========================================
echo Starting Backend Server
echo ========================================
echo.

cd backend

echo Checking Python...
python --version
if errorlevel 1 (
    echo ERROR: Python not found!
    echo Please install Python 3.9+ and try again.
    pause
    exit /b 1
)

echo.
echo Installing dependencies if needed...
pip install -q fastapi uvicorn sqlalchemy psycopg2-binary motor pymongo pydantic pydantic-settings python-dotenv python-multipart

echo.
echo Starting FastAPI server on port 8000...
echo Backend will be available at: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.

python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

pause

