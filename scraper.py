# scraper.py

import requests
from bs4 import BeautifulSoup
import random
from datetime import datetime
import time

# Import configurations and database manager
import config
import database_manager

def get_page_html(url):
    """Fetches the HTML content of a URL with user-agent rotation."""
    headers = {
        'User-Agent': random.choice(config.USER_AGENTS)
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None

def parse_product_data(html, url):
    """Parses the HTML to extract product information."""
    if not html:
        return None

    soup = BeautifulSoup(html, 'html.parser')
    
    # --- IMPORTANT: These selectors are specific to books.toscrape.com ---
    # --- You MUST change them for other websites. ---
    try:
        product_name = soup.find('h1').text.strip()
        price_str = soup.find('p', class_='price_color').text.strip()
        availability_str = soup.find('p', class_='instock availability').text.strip()

        # --- Data Cleaning ---
        # Clean price
        price = float(price_str.replace('£', '').replace('Â', ''))
        
        # Clean availability (extract the number in stock)
        # Example: "In stock (22 available)" -> True
        is_available = "In stock" in availability_str
        
        # Get current timestamp
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        return {
            'timestamp': timestamp,
            'url': url,
            'product_name': product_name,
            'price': price,
            'is_available': is_available,
        }

    except AttributeError as e:
        print(f"Error parsing {url}. A required element was not found. Details: {e}")
        return None

def main():
    """Main function to run the scraper for all configured URLs."""
    print("Starting the scraper...")
    database_manager.init_db() # Ensure the database and table exist

    for url in config.URLS_TO_TRACK:
        print(f"Scraping: {url}")
        html = get_page_html(url)
        
        if html:
            product_data = parse_product_data(html, url)
            if product_data:
                database_manager.insert_data(product_data)
                print(f"  > Successfully scraped and saved: {product_data['product_name']}")
            else:
                print(f"  > Failed to parse data from the URL.")
        else:
            print(f"  > Failed to retrieve HTML from the URL.")
            
        # Be a good web citizen: wait a bit between requests
        time.sleep(random.randint(2, 5))

    print("Scraping complete.")

if __name__ == '__main__':
    main()