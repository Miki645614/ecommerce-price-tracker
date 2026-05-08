# seed_database.py

import random
from datetime import datetime, timedelta

# Import our project modules
import config
import database_manager
import scraper

# --- Configuration for Fake Data Generation ---
# How many days of historical data to generate for each product.
NUM_DAYS_HISTORY = 60

# The base price for each product URL. We'll use this as the starting point.
# The script will scrape the actual current price to use as the most recent price.
# You can define starting points here if you wish, but scraping is more robust.

# How much the price can fluctuate each day (in currency units).
# A value of 0.5 means the price can change by a maximum of £0.50 up or down per day.
MAX_PRICE_FLUCTUATION = 1.5

# The chance (out of 1.0) that the product is "In Stock" on any given day.
AVAILABILITY_CHANCE = 0.95


def get_product_details_for_seeding():
    """
    Scrapes the initial, real details for each product URL.
    This ensures we have the correct product names and the most recent price.
    """
    product_details = {}
    print("Scraping initial product details...")
    for url in config.URLS_TO_TRACK:
        html = scraper.get_page_html(url)
        if html:
            data = scraper.parse_product_data(html, url)
            if data:
                product_details[url] = {
                    'name': data['product_name'],
                    'current_price': data['price']
                }
                print(f"  > Fetched: {data['product_name']}")
    return product_details

def seed_database():
    """
    Clears the existing database and fills it with generated historical data.
    """
    print("\n--- Starting Database Seeding ---")

    # Initialize the database (creates the file and table if they don't exist)
    database_manager.init_db()
    
    # Get a connection and cursor to clear the table first
    conn = database_manager.get_db_connection()
    cursor = conn.cursor()
    
    print("Clearing existing data from the 'prices' table...")
    cursor.execute("DELETE FROM prices;")
    conn.commit()
    conn.close()
    
    # Get the real names and current prices to make the data look authentic
    product_details = get_product_details_for_seeding()
    
    if not product_details:
        print("Could not fetch product details. Aborting seed.")
        return

    print(f"\nGenerating {NUM_DAYS_HISTORY} days of historical data for each product...")

    # Loop through each product we need to track
    for url, details in product_details.items():
        product_name = details['name']
        
        # We use the real current price as our starting point and work backwards
        current_price = details['current_price']
        
        # Generate data for each day in our history
        for i in range(NUM_DAYS_HISTORY):
            # Calculate the timestamp for the historical entry (i days ago)
            timestamp = datetime.now() - timedelta(days=i)
            
            # For the most recent entry (i=0), use the actual scraped price.
            # For all older entries, simulate a price.
            if i == 0:
                price = current_price
            else:
                # Simulate a "random walk" for the price
                change = random.uniform(-MAX_PRICE_FLUCTUATION, MAX_PRICE_FLUCTUATION)
                # We apply the change to the *previous day's* price (which is current_price)
                price = round(current_price + change, 2)
                # Ensure price doesn't go below a reasonable minimum
                if price < 5.0:
                    price = 5.0 + random.uniform(0, 1)

            # Update current_price for the next (older) iteration
            current_price = price

            # Simulate availability
            is_available = random.random() < AVAILABILITY_CHANCE
            
            # Create the data dictionary to be inserted
            data_dict = {
                'timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S'),
                'url': url,
                'product_name': product_name,
                'price': price,
                'is_available': is_available,
            }
            
            # Insert the generated data point into the database
            database_manager.insert_data(data_dict)
            
        print(f"  > Generated data for: {product_name}")

    print("\n--- Database seeding complete! ---")
    print("You can now run 'streamlit run dashboard.py' to see the results.")

if __name__ == '__main__':
    seed_database()