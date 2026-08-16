import pandas as pd
from sqlalchemy import create_engine

# -----------------------------
# EXTRACT
# -----------------------------

input_file = "data/sales_data.csv"

df = pd.read_csv(input_file)

print("Raw Data:")
print(df)

print("\nNumber of rows:", len(df))
print("\nData Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())
# -----------------------------
# DATA CLEANING
# -----------------------------

# Remove duplicate records
df = df.drop_duplicates()

# Remove rows with missing critical values
df = df.dropna(subset=[
    "order_id",
    "order_date",
    "product",
    "quantity",
    "unit_price"
])

# Convert data types
df["order_id"] = df["order_id"].astype(int)
df["quantity"] = df["quantity"].astype(int)
df["unit_price"] = df["unit_price"].astype(float)

# Convert order date to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

print("\nData after cleaning:")
print(df)
# -----------------------------
# TRANSFORMATION
# -----------------------------

df["total_sales"] = df["quantity"] * df["unit_price"]
sales_summary = (
    df.groupby("category")["total_sales"]
    .sum()
    .reset_index()
)

print("\nSales Summary:")
print(sales_summary)
# -----------------------------
# LOAD
# -----------------------------

engine = create_engine("sqlite:///sales.db")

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

print("\nData successfully loaded into SQLite.")