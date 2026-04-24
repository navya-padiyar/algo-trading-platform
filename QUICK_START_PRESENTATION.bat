@echo off
echo ========================================
echo QUICK START FOR PRESENTATION
echo ========================================
echo.

echo Step 1: Installing missing dependencies...
pip install lxml
echo.

echo Step 2: Running real-time predictions...
python run_realtime_predictions.py
echo.

echo Step 3: Testing files...
python test_fixes.py
echo.

echo Step 4: Starting frontend...
echo Please open a new terminal and run: npm run dev
echo Then open: http://localhost:3000
echo.

echo ========================================
echo DONE! Frontend should be ready.
echo ========================================
pause

