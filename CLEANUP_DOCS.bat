@echo off
echo ========================================
echo   Cleaning Up Documentation Files
echo ========================================
echo.
echo This will delete ONLY documentation .md files
echo Project code will NOT be touched!
echo.
pause

echo.
echo Deleting documentation files...

REM Root level documentation files
del /Q "COMPLETE_STARTUP_GUIDE.md" 2>nul
del /Q "FIX_DATABASE_ERROR.md" 2>nul
del /Q "HOW_TO_OPEN_API_DOCS.md" 2>nul
del /Q "EXECUTE_PROJECT_COMMANDS.md" 2>nul
del /Q "QUICK_START.md" 2>nul
del /Q "FIX_VENV.md" 2>nul
del /Q "FIXED_COMMANDS.md" 2>nul
del /Q "FRONTEND_CHANGES.md" 2>nul
del /Q "QUICK_START_COMMANDS.md" 2>nul
del /Q "RUN_PROJECT_NOW.md" 2>nul
del /Q "COMPLETE_RUN_COMMANDS.md" 2>nul
del /Q "COMPLETE_COMMANDS.md" 2>nul
del /Q "LSTM_XGBOOST_INTEGRATION.md" 2>nul
del /Q "PROJECT_SUMMARY.md" 2>nul
del /Q "COMMANDS_TO_RUN_PROJECT.md" 2>nul
del /Q "PYTORCH_LSTM_GUIDE.md" 2>nul
del /Q "DBMS_ASPECTS.md" 2>nul
del /Q "RUN_LSTM_COMMANDS.md" 2>nul
del /Q "RUN_NOW.md" 2>nul
del /Q "QUICK_START_NO_TENSORFLOW.md" 2>nul
del /Q "INSTALL_DEPENDENCIES.md" 2>nul
del /Q "FIX_TENSORFLOW.md" 2>nul
del /Q "RUN_NOTEBOOK_GUIDE.md" 2>nul
del /Q "FRONTEND_TECH_STACK.md" 2>nul
del /Q "COMMAND_CHAIN.md" 2>nul
del /Q "LSTM_INTEGRATION_GUIDE.md" 2>nul
del /Q "SETUP.md" 2>nul
del /Q "INTEGRATION_COMPLETE.md" 2>nul
del /Q "TESTING_GUIDE.md" 2>nul
del /Q "FEATURES.md" 2>nul

REM Backend documentation files
del /Q "backend\MIGRATION_GUIDE.md" 2>nul
del /Q "backend\NEXT_STEPS.md" 2>nul
del /Q "backend\QUICK_START_WINDOWS.md" 2>nul
del /Q "backend\SIMPLE_SETUP.md" 2>nul
del /Q "backend\WINDOWS_SETUP_GUIDE.md" 2>nul
del /Q "backend\SETUP_GUIDE.md" 2>nul

echo.
echo ========================================
echo   Cleanup Complete!
echo ========================================
echo.
echo Documentation files deleted.
echo Project code is untouched.
echo.
echo Files KEPT (important):
echo   - README.md (main readme)
echo   - backend\README.md
echo   - backend\ARCHITECTURE.md
echo.
pause

