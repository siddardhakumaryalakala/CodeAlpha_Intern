
import requests
from bs4 import BeautifulSoup

print("=" * 50)
print("   BEGINNER WEB SCRAPER — BeautifulSoup Basics")
print("=" * 50)

# ----------------------------------------------------------
# STEP 1: Send a request to the website (like opening a browser)
# ----------------------------------------------------------
url = "https://quotes.toscrape.com"
print(f"\n Visiting: {url}")

response = requests.get(url)

# Check if website opened successfully
if response.status_code == 200:
    print(" Website loaded successfully!")
else:
    print(f" Failed. Status code: {response.status_code}")
    exit()

# ----------------------------------------------------------
# STEP 2: Parse the HTML (read and understand the page)
# ----------------------------------------------------------
soup = BeautifulSoup(response.text, "html.parser")
print("\n HTML parsed successfully!")

# ----------------------------------------------------------
# STEP 3: Find elements by TAG
# ----------------------------------------------------------
print("\n--- Finding by TAG ---")

# Find the FIRST <h1> tag
page_title = soup.find("h1")
print(f"Page Title (h1): {page_title.text.strip()}")

# Find ALL <small> tags (author names)
authors = soup.find_all("small", class_="author")
print(f"\nAuthors found: {len(authors)}")
for i, author in enumerate(authors, 1):
    print(f"  {i}. {author.text}")

# ----------------------------------------------------------
# STEP 4: Find elements by CLASS
# ----------------------------------------------------------
print("\n--- Finding by CLASS ---")

quotes = soup.find_all("span", class_="text")
print(f"Quotes found: {len(quotes)}")
for i, quote in enumerate(quotes[:3], 1):  # show first 3
    print(f"  {i}. {quote.text[:60]}...")

# ----------------------------------------------------------
# STEP 5: Find elements by nested structure
# ----------------------------------------------------------
print("\n--- Finding Tags (nested) ---")

quote_divs = soup.find_all("div", class_="tags")
for i, tag_div in enumerate(quote_divs[:3], 1):
    tags = [a.text for a in tag_div.find_all("a", class_="tag")]
    print(f"  Quote {i} tags: {tags}")

print("\n Beginner scraper complete!")

