@echo off
echo ============================================
echo   EDA TASK 2 - Exploratory Data Analysis
echo   Running All Scripts in Order...
echo ============================================
echo.

echo [SETUP] Installing required libraries...
pip install -r requirements.txt
echo.

echo [1/5] Exploring Data Structure...
python scripts/01_explore_structure.py
echo.

echo [2/5] Asking Meaningful Questions...
python scripts/02_ask_meaningful_questions.py
echo.

echo [3/5] Finding Trends, Patterns and Anomalies...
python scripts/03_trends_patterns_anomalies.py
echo.

echo [4/5] Running Hypothesis Tests...
python scripts/04_hypothesis_testing.py
echo.

echo [5/5] Detecting Data Quality Issues...
python scripts/05_data_quality_issues.py
echo.

echo ============================================
echo   ALL DONE!
echo   Check the visuals/ folder for all charts.
echo ============================================
pause
