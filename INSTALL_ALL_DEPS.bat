@echo off
echo ========================================
echo Installing All Dependencies
echo ========================================
echo.

pip install lxml
pip install yfinance
pip install pandas numpy torch xgboost scikit-learn ta requests

echo.
echo ========================================
echo All dependencies installed!
echo ========================================
pause

