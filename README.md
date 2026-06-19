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

- [X] Use BeautifulSoup to extract data
- [X] Identify and collect relevant datasets
- [X] Handle HTML structure and navigation
- [X] Create custom datasets for analysis
- [X] Scrapy spider included (advanced)
- [X] No-code tools mentioned in notes

---

## 📌 PRACTICE WEBSITES USED

| Website                     | Data Scraped          |
| --------------------------- | --------------------- |
| https://books.toscrape.com  | Books, Prices, Rating |
| https://quotes.toscrape.com | Quotes, Authors, Tags |

Both are **safe and legal** to scrape — made for practice!
# ✅ TASK 2: Exploratory Data Analysis (EDA) — Complete Project

==================================================================

## 📊 Dataset Used: Titanic Passenger Data

The famous Titanic dataset (891 passengers) is already included in
`datasets/titanic.csv` — no need to download anything yourself!

It has a great mix for EDA practice: numeric columns (age, fare),
categorical columns (sex, class, embarked), and missing values —
exactly the kind of messy real-world data EDA is meant to handle.

---

## 📁 Folder Structure

```
EDA_Task2/
│
├── requirements.txt              ← Install all libraries
├── README.md                     ← This file
├── RUN_ALL.bat                   ← Double-click to run everything (Windows)
│
├── datasets/
│   └── titanic.csv                ← The dataset (already included)
│
├── scripts/
│   ├── 01_explore_structure.py           ← Variables & data types
│   ├── 02_ask_meaningful_questions.py    ← Frame & answer key questions
│   ├── 03_trends_patterns_anomalies.py   ← Charts: trends + outliers
│   ├── 04_hypothesis_testing.py          ← Statistical tests (chi-sq, t-test)
│   └── 05_data_quality_issues.py         ← Missing data, duplicates, etc.
│
├── visuals/                       ← Charts auto-saved here after running
│   └── (auto-generated .png files)
│
└── notes/
    └── concepts.md                ← All EDA theory explained
```

---

## 🚀 HOW TO RUN (Step by Step)

### Step 1 — Install Python

https://www.python.org/downloads/ (check "Add Python to PATH")

### Step 2 — Install Libraries

Open CMD/Terminal inside this folder:

```
pip install -r requirements.txt
```

### Step 3 — Run Scripts IN ORDER (each builds on the last)

```
python scripts/01_explore_structure.py
python scripts/02_ask_meaningful_questions.py
python scripts/03_trends_patterns_anomalies.py
python scripts/04_hypothesis_testing.py
python scripts/05_data_quality_issues.py
```

Or just double-click `RUN_ALL.bat` to run everything in one go.

### Step 4 — Check Results

- Console output shows all findings and stats
- `visuals/` folder will contain 5 chart images

---

## ✅ TASK CHECKLIST — How Each Script Maps to Your Task

| Task Requirement                          | Script                              |
| ----------------------------------------- | ----------------------------------- |
| Ask meaningful questions before analysis  | `02_ask_meaningful_questions.py`  |
| Explore data structure (variables, types) | `01_explore_structure.py`         |
| Identify trends, patterns, anomalies      | `03_trends_patterns_anomalies.py` |
| Test hypotheses & validate with stats     | `04_hypothesis_testing.py`        |
| Detect data issues/problems               | `05_data_quality_issues.py`       |

---

## 📈 KEY FINDINGS (Already Discovered For You)

- **Gender mattered most:** Females survived at ~74% vs males at ~19%
- **Class mattered:** 1st class survival ~63% vs 3rd class ~24%
- **Both findings are statistically significant** (p < 0.05, chi-square test)
- **Fare correlates with survival** (wealthier passengers/higher decks survived more)
- **Data issues found:** missing `age` (20%) and `deck` (77%) values, plus
  redundant columns (`survived`/`alive`, `class`/`pclass`)

