@echo off
echo ========================================
echo   Running Backtest: Portfolio vs QQQ
echo ========================================
echo.

echo [1/3] Checking prerequisites...
if not exist "signals_for_tradingview.csv" (
    echo ERROR: signals_for_tradingview.csv not found!
    echo Please run xgboost_portfolio.py first!
    pause
    exit /b 1
)

echo [2/3] Running backtest...
python compare_vs_nasdaq.py
if errorlevel 1 (
    echo ERROR: Backtest failed!
    pause
    exit /b 1
)

echo.
echo [3/3] Exporting to JSON...
python export_jsons.py
if errorlevel 1 (
    echo ERROR: Export failed!
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Backtest Complete!
echo ========================================
echo.
echo Showing detailed results...
python VIEW_BACKTEST_OUTPUT.py

echo.
echo Output files:
echo   - portfolio_vs_qqq.csv (backtest results)
echo   - public/portfolio_vs_qqq.json (for frontend)
echo.
echo Next steps:
echo   1. Refresh the Analytics page to see the graph
echo   2. Run VIEW_BACKTEST_OUTPUT.py anytime to see results
echo.
pause

