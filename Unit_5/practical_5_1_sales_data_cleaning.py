# Name: Aditya Pratap Singh
# Roll Number: RU-25-10105
# Unit: Unit 5
# Question Number: 5.1

"""End-to-End Sales Data Cleaning & Aggregation using Pandas."""

from pathlib import Path
import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
RAW_CSV_PATH = BASE_DIR / "raw_sales_data.csv"
CLEANED_CSV_PATH = BASE_DIR / "cleaned_sales_data.csv"


def build_raw_sales_dataframe() -> pd.DataFrame:
    """Construct a 18-row sales DataFrame containing intentional NaNs and 2 duplicate rows."""
    rows = [
        ("ORD1001", "2026-01-05", "North", "Electronics", "Wireless Mouse", 5, 799.0),
        ("ORD1002", "2026-01-06", "South", "Furniture", "Study Desk", 2, 6500.0),
        ("ORD1003", "2026-01-07", "East", "Stationery", "Notebook Pack", np.nan, 240.0),
        ("ORD1004", "2026-01-08", "West", "Electronics", "USB-C Hub", 4, 1450.0),
        ("ORD1005", "2026-01-09", np.nan, "Electronics", "Mechanical Keyboard", 3, 2800.0),
        ("ORD1006", "2026-01-10", "South", "Stationery", "Gel Pen Set", 12, np.nan),
        ("ORD1007", "2026-01-11", "North", "Furniture", "Ergonomic Chair", 1, 8900.0),
        ("ORD1008", "2026-01-12", "East", np.nan, "Desk Lamp", 6, 950.0),
        ("ORD1009", "2026-01-13", "West", "Stationery", "Planner 2026", 8, 320.0),
        ("ORD1010", "2026-01-14", "North", "Electronics", "Bluetooth Speaker", 3, 2200.0),
        ("ORD1011", "2026-01-15", "South", "Electronics", "Webcam HD", np.nan, 1950.0),
        ("ORD1012", "2026-01-16", "East", "Furniture", "Monitor Stand", 4, 1350.0),
        ("ORD1013", "2026-01-17", "West", "Furniture", "Bookshelf", 2, np.nan),
        ("ORD1014", "2026-01-18", "North", "Stationery", "Highlighter Set", 10, 180.0),
        ("ORD1015", "2026-01-19", "South", "Electronics", "SSD 1TB", 2, 5400.0),
        ("ORD1016", "2026-01-20", "East", "Electronics", "Power Bank", 5, 1299.0),
        # 2 intentional duplicate rows
        ("ORD1001", "2026-01-05", "North", "Electronics", "Wireless Mouse", 5, 799.0),
        ("ORD1010", "2026-01-14", "North", "Electronics", "Bluetooth Speaker", 3, 2200.0),
    ]
    columns = [
        "Order_ID",
        "Date",
        "Region",
        "Category",
        "Product",
        "Units_Sold",
        "Unit_Price",
    ]
    return pd.DataFrame(rows, columns=columns)


def main() -> None:
    """Clean, impute, align Series arithmetic, slice, and aggregate sales data."""
    raw_df = build_raw_sales_dataframe()
    raw_df.to_csv(RAW_CSV_PATH, index=False)

    print("=== End-to-End Sales Data Cleaning & Aggregation ===")
    print(f"Raw Shape         : {raw_df.shape}")
    print(f"Duplicate Rows    : {int(raw_df.duplicated().sum())}")
    print("Missing Values (Before):\n", raw_df.isna().sum())

    # 1. Remove duplicate rows
    df = raw_df.drop_duplicates().copy()

    # 2. Impute missing values using median (numeric) and mode (categorical)
    for col in ("Units_Sold", "Unit_Price"):
        df[col] = df[col].fillna(df[col].median())
    for col in ("Region", "Category"):
        df[col] = df[col].fillna(df[col].mode().iloc[0])

    df["Units_Sold"] = df["Units_Sold"].astype(int)

    # 3. Compute Total_Sales via Series arithmetic and index alignment
    units_series = df.set_index("Order_ID")["Units_Sold"]
    price_series = df.set_index("Order_ID")["Unit_Price"]
    # Reversed-index bonus multiplier Series to showcase automatic Pandas index alignment
    promo_multiplier = pd.Series(
        1.0, index=df["Order_ID"].iloc[::-1], dtype=float
    )
    promo_multiplier.loc[["ORD1002", "ORD1015"]] = 0.95  # 5% bulk discount on select orders
    aligned_sales = (units_series * price_series * promo_multiplier).round(2)

    df["Total_Sales"] = df["Order_ID"].map(aligned_sales)
    df.to_csv(CLEANED_CSV_PATH, index=False)

    print(f"\nCleaned Shape     : {df.shape}")
    print("Missing Values (After):\n", df.isna().sum())

    # 4. Indexing & filtering using loc and iloc
    high_value_electronics = df.loc[
        (df["Category"] == "Electronics") & (df["Total_Sales"] >= 5000.0),
        ["Order_ID", "Region", "Product", "Units_Sold", "Total_Sales"],
    ]
    top_slice_iloc = df.iloc[:5, [0, 2, 3, 7]]

    print("\n--- Filtered High-Value Electronics (.loc) ---")
    print(high_value_electronics.to_string(index=False))

    print("\n--- First 5 Transactions Selected via .iloc ---")
    print(top_slice_iloc.to_string(index=False))

    # 5. Grouped summaries & descriptive statistics
    region_summary = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
    category_summary = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)

    print("\n--- Sales Summary by Region ---")
    print(region_summary)

    print("\n--- Sales Summary by Category ---")
    print(category_summary)

    print("\n--- Descriptive Statistics (describe()) ---")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))


if __name__ == "__main__":
    main()
