@echo off
REM Simple batch script to run LSTM notebook
REM Usage: Just double-click this file or run: run_lstm_simple.bat

echo ======================================================================
echo Running LSTM Notebook
echo ======================================================================
echo.

cd /d "%~dp0"

REM Check if PyTorch is installed (LSTM uses PyTorch now)
echo [1/5] Checking PyTorch and dependencies...
python -c "import torch; print('PyTorch version:', torch.__version__)" 2>nul
if errorlevel 1 (
    echo ERROR: PyTorch not found!
    echo.
    echo Installing PyTorch (CPU version)...
    pip install torch
    if errorlevel 1 (
        echo.
        echo ERROR: Could not install PyTorch.
        pause
        exit /b 1
    )
)

REM Check pandas and other dependencies
python -c "import pandas, numpy, yfinance; print('All dependencies OK')" 2>nul
if errorlevel 1 (
    echo WARNING: Some dependencies missing. Installing...
    pip install pandas numpy yfinance scikit-learn
)

echo.
echo [2/5] Checking for XGBoost portfolio...
if not exist "public\portfolio.json" (
    echo WARNING: Portfolio not found. Running XGBoost first...
    py xgboost_portfolio.py --top_k 20
    py export_jsons.py
)

echo.
echo [3/5] Executing PyTorch LSTM (Direct Python Script)...
echo This may take several minutes...
python run_lstm_direct.py

if errorlevel 1 (
    echo.
    echo ERROR: LSTM execution failed!
    echo Check the error messages above.
    pause
    exit /b 1
)

echo.
echo [4/5] Checking for predictions...
if exist "lstm_preds.csv" (
    echo SUCCESS: lstm_preds.csv created!
) else (
    echo WARNING: lstm_preds.csv not found. Check notebook for errors.
)

echo.
echo [5/5] Exporting JSONs...
py export_jsons.py

echo.
echo ======================================================================
echo LSTM execution complete!
echo ======================================================================
echo.
echo Next steps:
echo   1. Check lstm_preds.csv for predictions
echo   2. Start frontend: npm run dev
echo   3. View results at: http://localhost:3000/dashboard/trading
echo.
pause








