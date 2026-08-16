import sys
import os
import pandas as pd
from sqlalchemy import create_engine


# ==========================================
# 1. EXTRACT
# ==========================================

def extract_data(file_path):
    print("\n========== EXTRACT ==========")

    if not os.path.exists(file_path):
        print(f"Error: File not found -> {file_path}")
        sys.exit(1)

    try:
        df = pd.read_csv(file_path)
        print(f"File loaded successfully: {file_path}")
        print(f"Records received: {len(df)}")
        return df

    except Exception as e:
        print(f"Error while reading CSV: {e}")
        sys.exit(1)


# ==========================================
# 2. VALIDATE SCHEMA
# ==========================================

def validate_schema(df):

    print("\n========== SCHEMA VALIDATION ==========")

    required_columns = [
        "order_id",
        "order_date",
        "customer_name",
        "product",
        "category",
        "quantity",
        "unit_price",
        "city"
    ]

    missing_columns = set(required_columns) - set(df.columns)

    if missing_columns:
        print("Schema validation failed!")
        print(f"Missing columns: {missing_columns}")
        sys.exit(1)

    print("Schema validation passed!")


# ==========================================
# 3. CLEAN DATA
# ==========================================

def clean_data(df):

    print("\n========== DATA CLEANING ==========")

    initial_rows = len(df)

    # Remove duplicate rows
    duplicates = df.duplicated().sum()
    df = df.drop_duplicates()

    print(f"Duplicate rows removed: {duplicates}")

    # Remove rows with missing critical values
    before_missing = len(df)

    df = df.dropna(
        subset=[
            "order_id",
            "order_date",
            "product",
            "quantity",
            "unit_price"
        ]
    )

    missing_removed = before_missing - len(df)

    print(f"Rows removed due to missing values: {missing_removed}")

    # Convert numeric columns safely
    df["quantity"] = pd.to_numeric(
        df["quantity"],
        errors="coerce"
    )

    df["unit_price"] = pd.to_numeric(
        df["unit_price"],
        errors="coerce"
    )

    # Remove invalid numeric values
    before_invalid = len(df)

    df = df.dropna(
        subset=["quantity", "unit_price"]
    )

    df = df[
        (df["quantity"] > 0) &
        (df["unit_price"] > 0)
    ]

    invalid_removed = before_invalid - len(df)

    print(f"Invalid rows removed: {invalid_removed}")

    # Convert date
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

    # Remove invalid dates
    before_dates = len(df)

    df = df.dropna(subset=["order_date"])

    invalid_dates = before_dates - len(df)

    print(f"Rows removed due to invalid dates: {invalid_dates}")

    # Convert order_id
    df["order_id"] = pd.to_numeric(
        df["order_id"],
        errors="coerce"
    )

    df = df.dropna(subset=["order_id"])

    df["order_id"] = df["order_id"].astype(int)

    final_rows = len(df)

    print(f"Initial records: {initial_rows}")
    print(f"Clean records: {final_rows}")

    return df


# ==========================================
# 4. TRANSFORM DATA
# ==========================================

def transform_data(df):

    print("\n========== TRANSFORMATION ==========")

    # Calculate total sales
    df["total_sales"] = (
        df["quantity"] *
        df["unit_price"]
    )

    # Sales summary by category
    sales_summary = (
        df.groupby("category")["total_sales"]
        .sum()
        .reset_index()
    )

    print("Transformation completed.")
    print("\nSales Summary:")
    print(sales_summary)

    return df, sales_summary


# ==========================================
# 5. LOAD DATA
# ==========================================

def load_data(df, sales_summary):

    print("\n========== LOAD ==========")

    engine = create_engine(
        "sqlite:///sales.db"
    )

    df.to_sql(
        "sales",
        con=engine,
        if_exists="replace",
        index=False
    )

    sales_summary.to_sql(
        "sales_summary",
        con=engine,
        if_exists="replace",
        index=False
    )

    print("Clean sales data loaded into SQLite.")
    print("Sales summary loaded into SQLite.")


# ==========================================
# MAIN PIPELINE
# ==========================================

def main():

    print("\n===================================")
    print("     SALES DATA ETL PIPELINE")
    print("===================================")

    # Check command-line input
    if len(sys.argv) < 2:
        print(
            "\nUsage:"
        )
        print(
            "python src/etl_pipeline.py <csv_file_path>"
        )

        sys.exit(1)

    file_path = sys.argv[1]

    # Run ETL pipeline
    df = extract_data(file_path)

    validate_schema(df)

    cleaned_df = clean_data(df)

    transformed_df, sales_summary = transform_data(
        cleaned_df
    )

    load_data(
        transformed_df,
        sales_summary
    )

    print("\n===================================")
    print(" ETL PIPELINE COMPLETED SUCCESSFULLY")
    print("===================================")


if __name__ == "__main__":
    main()