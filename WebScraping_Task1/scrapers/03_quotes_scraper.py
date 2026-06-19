
import requests
from bs4 import BeautifulSoup
import csv
import os

print("=" * 50)
print("   QUOTES SCRAPER — Authors & Tags Dataset")
print("=" * 50)

os.makedirs("datasets", exist_ok=True)

url = "https://quotes.toscrape.com"
print(f"\n🌐 Scraping: {url}")

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# ----------------------------------------------------------
# Extract all quotes from the page
# ----------------------------------------------------------
quotes_data = []

quote_blocks = soup.find_all("div", class_="quote")
print(f"✅ Found {len(quote_blocks)} quotes")

for block in quote_blocks:
    # Quote text (remove the curly quotes "..." around it)
    quote_text = block.find("span", class_="text").text
    quote_text = quote_text.replace("\u201c", "").replace("\u201d", "").strip()
    
    # Author name
    author = block.find("small", class_="author").text.strip()
    
    # Author link (bio page)
    author_link = "https://quotes.toscrape.com" + block.find("a")["href"]
    
    # Tags as comma-separated string
    tags = [a.text for a in block.find_all("a", class_="tag")]
    tags_str = ", ".join(tags)
    
    quotes_data.append({
        "Quote": quote_text,
        "Author": author,
        "Tags": tags_str,
        "Author Bio Link": author_link
    })

# ----------------------------------------------------------
# Save to CSV
# ----------------------------------------------------------
output_file = "datasets/quotes_dataset.csv"

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["Quote", "Author", "Tags", "Author Bio Link"])
    writer.writeheader()
    writer.writerows(quotes_data)

print(f"\n💾 Saved to: {output_file}")
print(f"📊 Total quotes: {len(quotes_data)}")

# ----------------------------------------------------------
# Preview
# ----------------------------------------------------------
print("\n📋 Preview:")
print("-" * 60)
for i, q in enumerate(quotes_data[:3], 1):
    print(f"\n{i}. \"{q['Quote'][:70]}...\"")
    print(f"   — {q['Author']}")
    print(f"   Tags: {q['Tags']}")

# ----------------------------------------------------------
# Analysis — most common authors
# ----------------------------------------------------------
from collections import Counter
author_counts = Counter([q["Author"] for q in quotes_data])
print("\n📊 Authors with most quotes:")
for author, count in author_counts.most_common(3):
    print(f"   {author}: {count} quote(s)")

print("\n✅ Quotes scraper complete!")
