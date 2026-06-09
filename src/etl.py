"""
etl.py
Extract -> Transform -> Load pipeline.

Reads the messy raw CSV, cleans it, derives a revenue column,
and loads a tidy table into a local SQLite warehouse (ecommerce.db).
Run this before analysis.py / visualize.py.
"""

import sqlite3
import pandas as pd

RAW = "data/raw_orders.csv"
DB = "data/ecommerce.db"


def extract() -> pd.DataFrame:
    return pd.read_csv(RAW)


def transform(df: pd.DataFrame) -> pd.DataFrame:
    rows_in = len(df)

    # 1. drop exact duplicates
    df = df.drop_duplicates().copy()

    # 2. coerce price text -> numeric (bad values become NaN, then dropped)
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    # 3. normalise dates from mixed formats
    df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", errors="coerce")

    # 4. clean categorical text: strip + title-case
    df["channel"] = df["channel"].str.strip().str.title()

    # 5. fill missing region with 'Unknown'
    df["region"] = df["region"].fillna("Unknown")

    # 6. drop rows we can't use (no price or no date)
    df = df.dropna(subset=["unit_price", "order_date"])

    # 7. derive revenue
    df["revenue"] = (df["unit_price"] * df["quantity"] * (1 - df["discount"])).round(2)

    # 8. helpful time columns
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

    rows_out = len(df)
    print(f"Transform: {rows_in} rows in -> {rows_out} rows out "
          f"({rows_in - rows_out} removed)")
    return df


def load(df: pd.DataFrame) -> None:
    with sqlite3.connect(DB) as conn:
        df.to_sql("orders", conn, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows -> {DB} (table: orders)")


if __name__ == "__main__":
    load(transform(extract()))
    print("ETL complete.")
