# Sales Insights ETL Pipeline

A beginner-friendly Data Engineering project demonstrating the Extract, Transform, Load (ETL) process using Python and SQL.

## 📁 Project Structure
- `sales_data.csv`: Raw input data containing transaction records.
- `etl_pipeline.py`: Python script that cleans, transforms, and loads the data into the database.
- `sales_warehouse.db`: SQLite database (generated after running the script).
- `analysis_queries.sql`: Pre-written SQL queries for data analysis.

## 🚀 How to Run
1. **Prerequisites**: Ensure you have Python and the pandas library installed.
   ```bash
   pip install pandas
   ```
2. **Execute the Pipeline**:
   ```bash
   python etl_pipeline.py
   ```
3. **Analyze the Data**: Open the `sales_warehouse.db` using any SQLite viewer or via Python to run the queries in `analysis_queries.sql`.

## 🛠️ ETL Details
- **Extract**: Reads raw CSV data.
- **Transform**: 
    - Removes duplicate orders.
    - Handles missing values (fills null prices with 0, quantities with 1).
    - Standardizes date formats.
    - Creates a new `total_amount` column (Feature Engineering).
- **Load**: Inserts the cleaned data into a SQLite database.

## 💬 Interview Talking Points
- **Automation**: "This pipeline replaces manual data cleaning with a repeatable Python script."
- **Data Quality**: "I implemented checks for duplicates and nulls to ensure downstream analysis is accurate."
- **Scalability**: "While this uses a CSV and SQLite, the logic can be easily scaled to cloud sources like AWS S3 and Redshift."
