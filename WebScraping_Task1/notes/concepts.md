  # 📚 WEB SCRAPING — All Concepts Explained
==========================================

## 1. WHAT IS WEB SCRAPING?
Web scraping is the automated process of extracting data from websites.
Instead of manually copying data, you write a program that does it for you.

## 2. HOW WEBSITES WORK (HTML Basics)
Every website is made of HTML tags:
  <h1>          → Main heading
  <h2><h3>      → Sub-headings
  <p>           → Paragraph
  <a href="">   → Link
  <div>         → Container/Box
  <span>        → Inline text
  <table>       → Table
  <img src="">  → Image
  <ul><li>      → List

## 3. KEY CONCEPTS

### requests library
- Sends HTTP requests to websites
- Like your browser visiting a URL
- response.status_code → 200 means OK
- response.text → the HTML content

### BeautifulSoup
- Parses (reads) HTML
- Lets you find specific elements
- Methods:
    soup.find("tag")              → first match
    soup.find_all("tag")          → all matches
    soup.find("tag", class_="x") → by class
    soup.find("tag", id="y")     → by id
    element.text                  → get text
    element["href"]               → get attribute

### Scrapy
- Full web crawling framework
- Handles requests, parsing, following links
- Better for large scale (1000s of pages)
- Uses "spiders" — classes that define crawl behavior

## 4. NO-CODE TOOLS
- Octoparse: https://www.octoparse.com (point and click)
- ParseHub: https://www.parsehub.com (visual scraper)
- Good for non-programmers

## 5. PAGINATION (Multiple Pages)
Websites split data across pages.
To scrape all pages:
  1. Find the "Next" button in HTML
  2. Get its href (link)
  3. Visit that page
  4. Repeat until no Next button

## 6. SAVING DATA
- CSV  → use Python's csv module (spreadsheet format)
- JSON → use Python's json module (structured format)
- DB   → use sqlite3 or pandas (database)

## 7. ETHICAL SCRAPING RULES
  ✅ Only scrape public data
  ✅ Check robots.txt first (e.g. site.com/robots.txt)
  ✅ Add delays between requests (time.sleep)
  ✅ Don't overload servers
  ❌ Don't scrape login-protected pages
  ❌ Don't scrape copyrighted content for commercial use

## 8. TOOLS SUMMARY  
  Tool          | Use Case
  --------------|-----------------------------
  requests      | Fetch web pages
  BeautifulSoup | Parse and extract HTML
  Scrapy        | Large scale crawling
  pandas        | Data analysis on scraped data
  csv           | Save data to spreadsheets
  time.sleep()  | Add delays (be polite)

## 9. INSPECTING WEBSITES (Chrome DevTools)
  1. Open Chrome → Go to any website
  2. Right-click on any element → "Inspect"
  3. HTML panel opens on the right
  4. Find the tag, class, or id of your data
  5. Use that in your BeautifulSoup code

## 10. COMMON ERRORS & FIXES
  Error                        | Fix
  -----------------------------|---------------------------
  status_code 403              | Website blocked you. Add headers
  AttributeError: NoneType     | Element not found. Check your selector
  ConnectionError              | No internet or wrong URL
  UnicodeEncodeError in CSV    | Add encoding="utf-8" to open()
