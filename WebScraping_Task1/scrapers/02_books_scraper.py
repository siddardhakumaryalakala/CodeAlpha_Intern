
import requests
from bs4 import BeautifulSoup
import csv
import os

print("=" * 50)
print("   BOOKS SCRAPER — Creating a Real Dataset")
print("=" * 50)

# ----------------------------------------------------------
# Setup
# ----------------------------------------------------------
url = "https://books.toscrape.com"
os.makedirs("datasets", exist_ok=True)  # create folder if missing

# Rating map — website uses words, we convert to numbers
RATING_MAP = {
    "One": 1, "Two": 2, "Three": 3,
    "Four": 4, "Five": 5
}

# ----------------------------------------------------------
# Scraping function
# ----------------------------------------------------------
def scrape_books(page_url):
    """Scrapes all books from a single page."""
    response = requests.get(page_url)
    soup = BeautifulSoup(response.text, "html.parser")
    
    books = []
    all_books = soup.find_all("article", class_="product_pod")
    
    for book in all_books:
        # --- Title ---
        title = book.h3.a["title"]
        
        # --- Price ---
        price_text = book.find("p", class_="price_color").text
        price = price_text.replace("£", "").replace("Â", "").strip()
        
        # --- Rating ---
        rating_class = book.find("p", class_="star-rating")["class"][1]
        rating = RATING_MAP.get(rating_class, 0)
        
        # --- Availability ---
        availability = book.find("p", class_="instock availability").text.strip()
        
        books.append({
            "Title": title,
            "Price (£)": price,
            "Rating (out of 5)": rating,
            "Availability": availability
        })
    
    return books

# ----------------------------------------------------------
# Run scraper on first page
# ----------------------------------------------------------
print(f"\n🌐 Scraping: {url}")
books_data = scrape_books(url)
print(f"✅ Found {len(books_data)} books on page 1")

# ----------------------------------------------------------
# Save to CSV
# ----------------------------------------------------------
output_file = "datasets/books_dataset.csv"
fieldnames = ["Title", "Price (£)", "Rating (out of 5)", "Availability"]

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(books_data)

print(f"\n💾 Dataset saved to: {output_file}")
print(f"📊 Total books saved: {len(books_data)}")

# ----------------------------------------------------------
# Preview the data
# ----------------------------------------------------------
print("\n📋 Preview (first 5 books):")
print("-" * 70)
print(f"{'Title':<45} {'Price':>8} {'Rating':>8}")
print("-" * 70)
for book in books_data[:5]:
    title_short = book['Title'][:43] + ".." if len(book['Title']) > 43 else book['Title']
    print(f"{title_short:<45} £{book['Price (£)']:>7} {'⭐' * book['Rating (out of 5)']:>8}")
print("-" * 70)

# ----------------------------------------------------------
# Basic Analysis
# ----------------------------------------------------------
prices = [float(b["Price (£)"]) for b in books_data]
ratings = [b["Rating (out of 5)"] for b in books_data]

print(f"\n📈 Quick Analysis:")
print(f"   Cheapest book:  £{min(prices)}")
print(f"   Most expensive: £{max(prices)}")
print(f"   Average price:  £{sum(prices)/len(prices):.2f}")
print(f"   Average rating: {sum(ratings)/len(ratings):.1f} / 5")

print("\n✅ Books scraper complete!")

