# E-commerce Price Tracker & Competitor Analysis Dashboard

![E-commerce Price Tracker Dashboard](dashboard-demo.png)

## 🚀 About The Project

This project is a powerful tool for e-commerce businesses to monitor competitor pricing and track their own product price history. It automates the process of data collection through web scraping, stores the historical data in a database, and presents the insights in an interactive web dashboard.

This project demonstrates a full data pipeline and a clear understanding of solving real-world business problems with Python.

### Key Business Value:
*   **Dynamic Pricing:** Make informed pricing decisions based on competitor movements.
*   **Market Analysis:** Understand pricing trends and product availability in your niche.
*   **Historical Insight:** Track your own product's price elasticity and performance over time.

---

## ✨ Features

*   **Automated Web Scraping:** Fetches product name, price, and availability from a list of URLs.
*   **Robust Data Storage:** Uses SQLite to store time-series data for each product.
*   **Interactive Dashboard:** Built with Streamlit for a clean, fast, and interactive user experience.
*   **Price History Visualization:** A line chart shows how a product's price has changed over time.
*   **Competitor Snapshot:** Quickly view the current price and availability of any tracked product.
*   **Configurable & Extensible:** Easily add new URLs to track via a simple configuration file.

---

## 🛠️ Technologies Used

*   **Backend & Scraping:** Python
*   **Web Scraping:** `Requests` & `Beautiful Soup 4`
*   **Data Handling:** `Pandas`
*   **Database:** `SQLite`
*   **Web Dashboard:** `Streamlit`

---

## 🏁 Getting Started

Follow these instructions to get a local copy up and running.

### Prerequisites

*   Python 3.8+
*   pip

### Installation & Setup

1.  **Clone the repository:**
    ```sh
    git clone https://github.com/your-username/price-tracker.git
    cd price-tracker
    ```

2.  **Install the required packages:**
    ```sh
    pip install -r requirements.txt
    ```

3.  **(Optional) Customize your targets:**
    Open `config.py` and replace the URLs in the `URLS_TO_TRACK` list with the product pages you want to monitor.
    
    **Important:** You will likely need to update the HTML selectors in `scraper.py` inside the `parse_product_data` function to match the structure of your target website.

### Usage

1.  **Run the scraper to collect data:**
    This command will fetch the latest data for the products and save it to the `products.db` database file. You should run this periodically (e.g., daily) to build up a history.
    ```sh
    python scraper.py
    ```

2.  **Launch the interactive dashboard:**
    ```sh
    streamlit run dashboard.py
    ```
    Your web browser will automatically open with the dashboard.

---

## 💡 How It Works

The project is composed of three main components:

1.  **The Scraper (`scraper.py`):**
    *   Reads a list of product URLs from `config.py`.
    *   For each URL, it sends an HTTP request with a rotating User-Agent to mimic a real browser.
    *   It parses the returned HTML using Beautiful Soup to find and extract the product name, price, and availability.
    *   The cleaned data is then passed to the database manager.

2.  **The Database Manager (`database_manager.py`):**
    *   Handles all interactions with the SQLite database (`products.db`).
    *   It contains functions to initialize the database and table, and to insert new price records.

3.  **The Dashboard (`dashboard.py`):**
    *   A web application built with Streamlit.
    *   It queries the SQLite database to fetch all the historical price data.
    *   It uses Pandas for data manipulation and presents an interactive dropdown to select a product.
    *   It visualizes the price history for the selected product using a line chart and displays the most recent data.
