
import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "data" / "raw" / "orders.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"
DATABASE_FILE = OUTPUT_DIR / "sales.db"
REPORT_FILE = OUTPUT_DIR / "data_quality_report.txt"


def extract_data():
    print("Extracting data...")
    df = pd.read_csv(INPUT_FILE)
    print("Original records:", len(df))
    return df


def transform_data(df):
    print("\nCleaning data...")

    original_count = len(df)

    for column in ["customer_name", "product"]:
        df[column] = df[column].astype("string").str.strip()

    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

    # Remove records with missing required values
    before_missing_check = len(df)

    df = df.dropna(subset=[
        "order_id", "order_date", "customer_name",
        "product", "quantity", "unit_price"
    ])

    missing_removed = before_missing_check - len(df)

    # Remove duplicate orders
    before_duplicate_check = len(df)

    df = df.drop_duplicates(subset=["order_id"], keep="first")

    duplicates_removed = before_duplicate_check - len(df)

    # Remove invalid quantities and prices
    before_validation = len(df)

    df = df[
        (df["quantity"] > 0) &
        (df["unit_price"] > 0)
    ].copy()

    invalid_removed = before_validation - len(df)

    # Calculate total sales
    df["total_sales"] = df["quantity"] * df["unit_price"]

    cleaned_count = len(df)

    # Generate data quality report
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    report = f"""
========================================
       E-COMMERCE DATA QUALITY REPORT
========================================

Original Records          : {original_count}
Missing Records Removed   : {missing_removed}
Duplicate Records Removed : {duplicates_removed}
Invalid Records Removed   : {invalid_removed}
----------------------------------------
Final Clean Records       : {cleaned_count}

Data Cleaning Status: SUCCESS

========================================
"""

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write(report)

    print("Cleaned records:", cleaned_count)
    print("Data quality report generated!")

    return df


def load_data(df):
    print("\nLoading data into SQLite...")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_FILE)

    df.to_sql("sales", connection, if_exists="replace", index=False)

    connection.close()

    print("Data successfully loaded!")
    print("Database location:", DATABASE_FILE)


def main():
    df = extract_data()
    cleaned_df = transform_data(df)
    load_data(cleaned_df)

    print("\nETL pipeline completed successfully!")


if __name__ == "__main__":
    main()
