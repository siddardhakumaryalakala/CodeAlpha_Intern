
import requests
from bs4 import BeautifulSoup
import csv
import time
import os

print("=" * 55)
print("   SCRAPY-STYLE SPIDER — Full Site Crawl")
print("=" * 55)

os.makedirs("datasets", exist_ok=True)

# ----------------------------------------------------------
# Spider Class (this is how Scrapy thinks)
# ----------------------------------------------------------
class QuotesSpider:
    """
    A spider that crawls quotes.toscrape.com
    This mimics how a real Scrapy spider works.
    """
    
    name = "quotes_spider"
    start_url = "https://quotes.toscrape.com"
    
    def __init__(self):
        self.all_quotes = []
        self.pages_visited = 0
        self.session = requests.Session()  # reuse connection (faster)
    
    def start_requests(self):
        """Entry point — spider starts here."""
        print(f"\n🕷️  Spider '{self.name}' starting...")
        print(f"🌐 Start URL: {self.start_url}\n")
        self.crawl(self.start_url)
    
    def crawl(self, url):
        """Visits a URL and calls parse()."""
        print(f"📄 Crawling: {url}")
        response = self.session.get(url, timeout=10)
        
        if response.status_code == 200:
            self.parse(response, url)
        else:
            print(f"   ⚠️ Failed: {response.status_code}")
    
    def parse(self, response, current_url):
        """Extract data from the page HTML."""
        soup = BeautifulSoup(response.text, "html.parser")
        self.pages_visited += 1
        
        # --- Extract all quotes on this page ---
        quote_blocks = soup.find_all("div", class_="quote")
        page_quotes = []
        
        for block in quote_blocks:
            quote_text = block.find("span", class_="text").text
            quote_text = quote_text.replace("\u201c", "").replace("\u201d", "").strip()
            author      = block.find("small", class_="author").text.strip()
            tags        = [a.text for a in block.find_all("a", class_="tag")]
            
            page_quotes.append({
                "Quote":  quote_text,
                "Author": author,
                "Tags":   ", ".join(tags),
                "Source Page": current_url
            })
        
        self.all_quotes.extend(page_quotes)
        print(f"   ✅ Extracted {len(page_quotes)} quotes (Total: {len(self.all_quotes)})")
        
        # --- Follow the NEXT page link (spider follows links!) ---
        next_page = soup.find("li", class_="next")
        if next_page:
            next_href = next_page.find("a")["href"]
            next_url = "https://quotes.toscrape.com" + next_href
            time.sleep(0.5)  # polite delay
            self.crawl(next_url)  # recursively crawl next page
    
    def save_results(self):
        """Save collected data to CSV."""
        output_file = "datasets/scrapy_style_quotes.csv"
        
        with open(output_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["Quote", "Author", "Tags", "Source Page"])
            writer.writeheader()
            writer.writerows(self.all_quotes)
        
        print(f"\n💾 Saved: {output_file}")
        return output_file

# ----------------------------------------------------------
# Run the spider
# ----------------------------------------------------------
spider = QuotesSpider()
spider.start_requests()
output = spider.save_results()

print(f"\n📊 Spider Results:")
print(f"   Pages crawled: {spider.pages_visited}")
print(f"   Total quotes:  {len(spider.all_quotes)}")

from collections import Counter
top_authors = Counter([q["Author"] for q in spider.all_quotes]).most_common(5)
print(f"\n🏆 Top 5 Most Quoted Authors:")
for author, count in top_authors:
    print(f"   {count}x — {author}")

# ----------------------------------------------------------
# REAL SCRAPY CODE (for reference — requires scrapy install)
# ----------------------------------------------------------
print("\n" + "=" * 55)
print("  REAL SCRAPY CODE (reference only — don't run here)")
print("=" * 55)

print("✅ All scrapers complete! Check the datasets/ folder.")
