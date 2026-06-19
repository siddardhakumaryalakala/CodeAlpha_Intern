@echo off
echo ============================================
echo   WEB SCRAPING TASK 1 - Running All Scripts
echo ============================================
echo.

echo [1/4] Installing requirements...
pip install -r requirements.txt
echo.

echo [2/4] Running Beginner Scraper...
python scrapers/01_beginner_scraper.py
echo.

echo [3/4] Running Books Dataset Scraper...
python scrapers/02_books_scraper.py
echo.

echo [4/4] Running Quotes Scraper...
python scrapers/03_quotes_scraper.py
echo.

echo ============================================
echo   ALL DONE! Check the datasets/ folder
echo ============================================
pause
