@echo off
echo ========================================
echo   Generating Portfolio Data
echo ========================================
echo.

echo [1/3] Running XGBoost Portfolio Selection...
python xgboost_portfolio.py --top_k 20
if errorlevel 1 (
    echo ERROR: Failed to run xgboost_portfolio.py
    pause
    exit /b 1
)

echo.
echo [2/3] Comparing Portfolio vs QQQ Benchmark...
python compare_vs_nasdaq.py
if errorlevel 1 (
    echo ERROR: Failed to run compare_vs_nasdaq.py
    pause
    exit /b 1
)

echo.
echo [3/3] Exporting to JSON for Frontend...
python export_jsons.py
if errorlevel 1 (
    echo ERROR: Failed to run export_jsons.py
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Portfolio Data Generated!
echo ========================================
echo.
echo Files created:
echo   - signals_for_tradingview.csv
echo   - portfolio_vs_qqq.csv
echo   - public/portfolio.json
echo   - public/portfolio_vs_qqq.json
echo.
echo Refresh the Analytics page to see the data!
echo.
pause



