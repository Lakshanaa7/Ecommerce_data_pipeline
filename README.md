# E-Commerce Sales Data Pipeline

This project processes e-commerce order data using Python and SQL. I built an ETL pipeline to clean raw sales records, remove duplicates, validate data, and store the cleaned data in SQLite.

## Project Overview

This project demonstrates an ETL (Extract, Transform, Load) pipeline that extracts raw sales data from a CSV file, cleans and transforms the data, and loads the processed records into an SQLite database.

It also performs SQL-based sales analysis and generates an automated data quality report.

## Technologies Used

- Python
- Pandas
- SQLite
- SQL
- Git and GitHub

## Project Structure

```text
ecommerce-data-pipeline/
│
├── data/
│   ├── raw/
│   │   └── orders.csv
│   │
│   └── processed/
│       └── data_quality_report.txt
│
├── src/
│   ├── etl.py
│   └── run_sql.py
│
├── sql/
│   └── analysis.sql
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Key Features

- Extracts sales data from CSV files.
- Handles missing values.
- Removes duplicate orders.
- Validates product prices and quantities.
- Calculates total sales.
- Stores cleaned data in an SQLite database.
- Performs SQL-based sales analysis.
- Generates an automated data quality report.

## Data Quality Results

| Metric | Result |
|---|---:|
| Original records | 8 |
| Missing records removed | 1 |
| Duplicate records removed | 1 |
| Invalid records removed | 1 |
| Final clean records | 5 |

## SQL Analysis

The project includes queries to:

1. Display cleaned sales records.
2. Calculate total revenue.
3. Count total orders.
4. Find best-selling products.
5. Calculate revenue by product.
6. Calculate daily revenue.

## Project Results

| Metric | Result |
|---|---:|
| Total orders | 5 |
| Total revenue | ₹1,23,750 |
| Highest revenue product | Laptop |
| Best-selling product by quantity | USB Cable |

## How to Run

**1. Clone the repository**

```bash
git clone https://github.com/Lakshanaa7/ecommerce-data-pipeline.git
```

**2. Navigate to the project folder**

```bash
cd ecommerce-data-pipeline
```

**3. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**4. Run the ETL pipeline**

```bash
python src/etl.py
```

**5. Execute SQL analysis**

```bash
python src/run_sql.py
```

## Future Improvements

- Integrate PostgreSQL.
- Automate the pipeline using Apache Airflow.
- Add automated data quality tests.
- Create a Power BI dashboard.
- Explore cloud-based data storage.

## Author

**Lakshanaa RM**

- GitHub: [Lakshanaa7](https://github.com/Lakshanaa7)
- LinkedIn: [Lakshanaa RM](https://www.linkedin.com/in/lakshanaa-rm-50ab263a5)
