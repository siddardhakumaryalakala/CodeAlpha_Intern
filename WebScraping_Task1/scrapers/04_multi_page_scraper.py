
import requests
from bs4 import BeautifulSoup
import csv
import time
import os

print("=" * 55)
print("   MULTI-PAGE SCRAPER — Handling Pagination")
print("=" * 55)

os.makedirs("datasets", exist_ok=True)

BASE_URL = "https://books.toscrape.com/catalogue/"
START_URL = "https://books.toscrape.com/catalogue/page-1.html"

RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

all_books = []
current_url = START_URL
page_number = 1
MAX_PAGES = 5  # scrape first 5 pages (set to 50 for all pages)

print(f"\n🔄 Scraping up to {MAX_PAGES} pages...\n")

# ----------------------------------------------------------
# Loop through pages
# ----------------------------------------------------------
while current_url and page_number <= MAX_PAGES:
    print(f"📄 Page {page_number}: {current_url}")
    
    response = requests.get(current_url)
    soup = BeautifulSoup(response.text, "html.parser")
    
    # --- Scrape all books on this page ---
    books_on_page = soup.find_all("article", class_="product_pod")
    
    for book in books_on_page:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text.replace("£", "").replace("Â", "").strip()
        rating_word = book.find("p", class_="star-rating")["class"][1]
        rating = RATING_MAP.get(rating_word, 0)
        available = book.find("p", class_="instock availability").text.strip()
        book_link = BASE_URL + book.h3.a["href"].replace("../", "")
        
        all_books.append({
            "Title": title,
            "Price (£)": price,
            "Rating": rating,
            "Availability": available,
            "Page": page_number,
            "Book URL": book_link
        })
    
    print(f"   ✅ Found {len(books_on_page)} books (Total so far: {len(all_books)})")
    
    # --- Find the NEXT page button ---
    next_btn = soup.find("li", class_="next")
    if next_btn and page_number < MAX_PAGES:
        next_href = next_btn.find("a")["href"]
        current_url = BASE_URL + next_href
    else:
        current_url = None  # no more pages
    
    page_number += 1
    time.sleep(1)  # be polite — wait 1 second between pages

# ----------------------------------------------------------
# Save everything to CSV
# ----------------------------------------------------------
output_file = "datasets/all_books_multipage.csv"
fieldnames = ["Title", "Price (£)", "Rating", "Availability", "Page", "Book URL"]

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(all_books)

print(f"\n💾 Full dataset saved: {output_file}")
print(f"📊 Total books collected: {len(all_books)}")

# ----------------------------------------------------------
# Analysis
# ----------------------------------------------------------
prices = [float(b["Price (£)"]) for b in all_books]
ratings = [b["Rating"] for b in all_books]

five_star = [b for b in all_books if b["Rating"] == 5]
cheap = sorted(all_books, key=lambda x: float(x["Price (£)"]))[:3]

print(f"\n📈 Dataset Analysis:")
print(f"   Total pages scraped: {page_number - 1}")
print(f"   Total books:         {len(all_books)}")
print(f"   Price range:         £{min(prices)} – £{max(prices)}")
print(f"   Average price:       £{sum(prices)/len(prices):.2f}")
print(f"   5-star books:        {len(five_star)}")

print(f"\n🏆 Top 3 Cheapest Books:")
for b in cheap:
    print(f"   £{b['Price (£)']} — {b['Title'][:50]}")

print("\n✅ Multi-page scraper complete!")

