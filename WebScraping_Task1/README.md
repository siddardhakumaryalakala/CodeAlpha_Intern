# DATA ANALYTICS INTERN BY CODE-ALPHA
# ✅ TASK 1: Web Scraping 
=============================================

## 📁 Folder Structure
```
WebScraping_Task1/
│
├── requirements.txt          ← Install all libraries
├── README.md                 ← This file (instructions)
│
├── scrapers/
│   ├── 01_beginner_scraper.py       ← BeautifulSoup basics
│   ├── 02_books_scraper.py          ← Scrape books dataset
│   ├── 03_quotes_scraper.py         ← Scrape quotes dataset
│   ├── 04_multi_page_scraper.py     ← Handle pagination
│   └── 05_scrapy_spider.py          ← Scrapy advanced scraper
│
├── datasets/                 ← CSV files saved here after running
│   └── (auto-generated)
│
└── notes/
    └── concepts.md           ← All concepts explained
```

---

## 🚀 HOW TO RUN (Step by Step)

### Step 1 — Install Python
Download from: https://www.python.org/downloads/
✅ Make sure to check "Add Python to PATH" during install

### Step 2 — Install Libraries
Open CMD or Terminal in this folder and run:
```
pip install -r requirements.txt
```

### Step 3 — Run Scrapers in Order
```
python scrapers/01_beginner_scraper.py
python scrapers/02_books_scraper.py
python scrapers/03_quotes_scraper.py
python scrapers/04_multi_page_scraper.py
python scrapers/05_scrapy_spider.py
```

### Step 4 — Check Results
All CSV datasets will be saved in the `datasets/` folder.

---

## ✅ TASK CHECKLIST
- [x] Use BeautifulSoup to extract data
- [x] Identify and collect relevant datasets
- [x] Handle HTML structure and navigation
- [x] Create custom datasets for analysis
- [x] Scrapy spider included (advanced)
- [x] No-code tools mentioned in notes

---

## 📌 PRACTICE WEBSITES USED
| Website                        | Data Scraped         |
|-------------------------------|----------------------|
| https://books.toscrape.com    | Books, Prices, Rating|
| https://quotes.toscrape.com   | Quotes, Authors, Tags|

Both are **safe and legal** to scrape — made for practice!
