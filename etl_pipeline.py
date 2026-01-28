import pandas as pd
import sqlite3
import os

def run_etl():
    print("--- Starting ETL Pipeline ---")

    # 1. EXTRACT
    input_file = 'sales_data.csv'
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found!")
        return

    print("Extracting data from CSV...")
    df = pd.read_csv(input_file)
    print(f"Raw data shape: {df.shape}")

    # 2. TRANSFORM
    print("Transforming data...")
    
    # Remove duplicates
    initial_count = len(df)
    df.drop_duplicates(inplace=True)
    print(f"Removed {initial_count - len(df)} duplicate rows.")

    # Handle Nulls: Fill missing prices with 0, missing quantities with 1
    df['price'] = df['price'].fillna(0)
    df['quantity'] = df['quantity'].fillna(1)

    # Type Casting: Ensure order_date is a proper datetime object
    # Handles both '2023-01-01' and '03/01/2023' formats
    df['order_date'] = pd.to_datetime(df['order_date'], dayfirst=False, errors='coerce')

    # Feature Engineering: Calculate Total Amount
    df['total_amount'] = df['price'] * df['quantity']
    
    # Drop rows where order_date failed to parse (data quality check)
    df = df.dropna(subset=['order_date'])

    print(f"Cleaned data shape: {df.shape}")

    # 3. LOAD
    print("Loading data into SQLite...")
    db_name = 'sales_warehouse.db'
    conn = sqlite3.connect(db_name)
    
    # Load data into 'sales' table (replaces if exists)
    df.to_sql('sales', conn, if_exists='replace', index=False)
    
    print(f"Data successfully loaded into {db_name} in table 'sales'.")
    
    # Quick Validation Check
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM sales")
    count = cursor.fetchone()[0]
    print(f"Validation: Total records in database = {count}")
    
    conn.close()
    print("--- ETL Job Completed Successfully ---")

if __name__ == "__main__":
    run_etl()
