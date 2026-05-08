# config.py

# --- User-Agent Configuration ---
# A list of user-agents to rotate through to avoid being blocked.
# You can find more user-agents at https://www.useragents.me/
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:90.0) Gecko/20100101 Firefox/90.0",
]

# --- Product URLs to Track ---
# NOTE: Scraping Amazon or eBay is very difficult due to advanced anti-bot measures.
# For a portfolio project, it's better to use a site that is easier to scrape.
# We will use 'books.toscrape.com', a website specifically designed for scraping practice.
# You can replace these with real URLs, but you'll need to adjust the selectors in scraper.py
URLS_TO_TRACK = [
    "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html",
    "http://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html",
    "http://books.toscrape.com/catalogue/soumission_998/index.html",
]

# --- Database Configuration ---
DB_FILE = "products.db"