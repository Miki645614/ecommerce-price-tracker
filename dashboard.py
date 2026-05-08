# dashboard.py

import streamlit as st
import pandas as pd
import sqlite3
import config

def load_data():
    """Loads all data from the SQLite database into a Pandas DataFrame."""
    conn = sqlite3.connect(config.DB_FILE)
    # The SQL query to fetch all records
    query = "SELECT * FROM prices"
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    # Convert timestamp column to datetime objects for plotting
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    # Convert availability from 1/0 to a more readable True/False
    df['is_available'] = df['is_available'].astype(bool)
    
    return df

# --- Streamlit App ---

st.set_page_config(page_title="E-commerce Price Tracker", layout="wide")
st.title("📊 E-commerce Price Tracker & Competitor Analysis Dashboard")

# Load the data from the database
try:
    data = load_data()

    if data.empty:
        st.warning("No data found. Please run the scraper first (`python scraper.py`).")
    else:
        # --- Sidebar for Product Selection ---
        st.sidebar.header("Product Selection")
        product_list = data['product_name'].unique()
        selected_product = st.sidebar.selectbox("Select a product to analyze", product_list)

        # Filter data for the selected product
        product_data = data[data['product_name'] == selected_product]

        # --- Main Dashboard Area ---
        st.header(f"Analysis for: {selected_product}")

        # Display current status using metrics
        latest_entry = product_data.sort_values(by='timestamp', ascending=False).iloc[0]
        
        col1, col2 = st.columns(2)
        col1.metric("Current Price", f"£{latest_entry['price']:.2f}")
        col2.metric("Availability", "In Stock" if latest_entry['is_available'] else "Out of Stock")

        # --- Price History Chart ---
        st.subheader("Price History Over Time")
        # Ensure the chart data is sorted by time
        chart_data = product_data.sort_values(by='timestamp')
        st.line_chart(
            chart_data,
            x='timestamp',
            y='price'
        )
        
        # --- Raw Data Table ---
        st.subheader("Historical Data")
        st.dataframe(product_data.sort_values(by='timestamp', ascending=False), use_container_width=True)

except (sqlite3.OperationalError, FileNotFoundError):
    st.error(f"Database file '{config.DB_FILE}' not found. Please run the scraper first (`python scraper.py`) to create it.")
except Exception as e:
    st.error(f"An error occurred: {e}")