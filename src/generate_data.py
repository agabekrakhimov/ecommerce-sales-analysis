"""
generate_data.py
Creates a realistic-but-messy raw e-commerce orders dataset.

The messiness is intentional: it mimics real-world exported data
(nulls, inconsistent casing, duplicate rows, numbers stored as text,
mixed date formats). The ETL step cleans all of this.
"""

import numpy as np
import pandas as pd

RNG = np.random.default_rng(42)
N_ORDERS = 5000

CATEGORIES = ["Electronics", "Home & Kitchen", "Clothing", "Books", "Sports", "Beauty"]
REGIONS = ["North", "South", "East", "West"]
CHANNELS = ["Web", "Mobile App", "Marketplace"]

def make_data() -> pd.DataFrame:
    start = pd.Timestamp("2024-01-01")
    order_dates = start + pd.to_timedelta(RNG.integers(0, 365, N_ORDERS), unit="D")

    category = RNG.choice(CATEGORIES, N_ORDERS, p=[0.28, 0.20, 0.22, 0.10, 0.12, 0.08])
    # category-dependent average price
    base_price = {
        "Electronics": 220, "Home & Kitchen": 75, "Clothing": 45,
        "Books": 18, "Sports": 60, "Beauty": 30,
    }
    unit_price = np.array([base_price[c] for c in category]) * RNG.uniform(0.6, 1.8, N_ORDERS)
    quantity = RNG.integers(1, 6, N_ORDERS)
    discount = RNG.choice([0, 0.05, 0.10, 0.15, 0.20], N_ORDERS, p=[0.5, 0.2, 0.15, 0.1, 0.05])

    df = pd.DataFrame({
        "order_id": [f"ORD-{100000 + i}" for i in range(N_ORDERS)],
        "order_date": order_dates,
        "customer_id": RNG.integers(1, 1500, N_ORDERS),
        "category": category,
        "region": RNG.choice(REGIONS, N_ORDERS),
        "channel": RNG.choice(CHANNELS, N_ORDERS, p=[0.45, 0.40, 0.15]),
        "unit_price": np.round(unit_price, 2),
        "quantity": quantity,
        "discount": discount,
    })

    # ---- inject realistic mess ----
    # 1. numbers stored as text in some rows
    df["unit_price"] = df["unit_price"].astype(object)
    text_idx = RNG.choice(N_ORDERS, 400, replace=False)
    df.loc[text_idx, "unit_price"] = df.loc[text_idx, "unit_price"].astype(str)

    # 2. null values scattered in region
    null_idx = RNG.choice(N_ORDERS, 150, replace=False)
    df.loc[null_idx, "region"] = np.nan

    # 3. inconsistent casing / whitespace in channel
    df.loc[RNG.choice(N_ORDERS, 300, replace=False), "channel"] = "  web  "

    # 4. mixed date format on a slice (string dates)
    mixed_idx = RNG.choice(N_ORDERS, 250, replace=False)
    df["order_date"] = df["order_date"].astype(object)
    df.loc[mixed_idx, "order_date"] = pd.to_datetime(
        df.loc[mixed_idx, "order_date"]
    ).dt.strftime("%m/%d/%Y")

    # 5. duplicate rows
    dupes = df.sample(80, random_state=1)
    df = pd.concat([df, dupes], ignore_index=True)

    return df


if __name__ == "__main__":
    out = "data/raw_orders.csv"
    make_data().to_csv(out, index=False)
    print(f"Wrote raw dataset -> {out}")
