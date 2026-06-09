"""
visualize.py
Reads the cleaned warehouse and produces portfolio-quality charts
saved as PNGs in /charts. Run after etl.py.
"""

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

DB = "data/ecommerce.db"

# ---- styling ----
plt.rcParams.update({
    "figure.dpi": 130,
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "axes.titleweight": "bold",
    "figure.autolayout": True,
})
INK = "#1f2a44"
ACCENT = "#2f6df0"
PALETTE = ["#2f6df0", "#22b8a3", "#f5a623", "#e0567a", "#7c5cff", "#5ac8fa"]


def q(sql: str) -> pd.DataFrame:
    with sqlite3.connect(DB) as conn:
        return pd.read_sql_query(sql, conn)


def money(x, _):
    return f"${x/1000:.0f}k" if x >= 1000 else f"${x:.0f}"


def chart_revenue_by_category():
    df = q("""SELECT category, SUM(revenue) revenue FROM orders
             GROUP BY category ORDER BY revenue DESC""")
    fig, ax = plt.subplots(figsize=(8, 4.6))
    bars = ax.barh(df["category"][::-1], df["revenue"][::-1], color=ACCENT)
    bars[-1].set_color("#f5a623")  # highlight top category
    ax.xaxis.set_major_formatter(FuncFormatter(money))
    ax.set_title("Revenue by Product Category", color=INK)
    ax.set_xlabel("Total revenue")
    for y, v in enumerate(df["revenue"][::-1]):
        ax.text(v, y, f"  ${v/1000:.0f}k", va="center", fontsize=9, color=INK)
    fig.savefig("charts/01_revenue_by_category.png", bbox_inches="tight")
    plt.close(fig)


def chart_monthly_trend():
    df = q("""SELECT order_month, SUM(revenue) revenue FROM orders
             GROUP BY order_month ORDER BY order_month""")
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    ax.plot(df["order_month"], df["revenue"], marker="o", color=ACCENT, lw=2.3)
    ax.fill_between(range(len(df)), df["revenue"], alpha=0.08, color=ACCENT)
    ax.yaxis.set_major_formatter(FuncFormatter(money))
    ax.set_title("Monthly Revenue Trend (2024)", color=INK)
    ax.set_ylabel("Revenue")
    ax.set_xticks(range(len(df)))
    ax.set_xticklabels([m[5:] for m in df["order_month"]])
    ax.set_xlabel("Month")
    fig.savefig("charts/02_monthly_trend.png", bbox_inches="tight")
    plt.close(fig)


def chart_channel_by_region():
    df = q("""SELECT region, channel, SUM(revenue) revenue FROM orders
             WHERE region != 'Unknown'
             GROUP BY region, channel""")
    pivot = df.pivot(index="region", columns="channel", values="revenue").fillna(0)
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    bottom = None
    for i, col in enumerate(pivot.columns):
        ax.bar(pivot.index, pivot[col], bottom=bottom,
               label=col, color=PALETTE[i % len(PALETTE)])
        bottom = pivot[col] if bottom is None else bottom + pivot[col]
    ax.yaxis.set_major_formatter(FuncFormatter(money))
    ax.set_title("Revenue by Region & Sales Channel", color=INK)
    ax.set_ylabel("Revenue")
    ax.legend(title="Channel", frameon=False)
    fig.savefig("charts/03_channel_by_region.png", bbox_inches="tight")
    plt.close(fig)


def chart_top_customers():
    df = q("""SELECT customer_id, SUM(revenue) ltv FROM orders
             GROUP BY customer_id ORDER BY ltv DESC LIMIT 10""")
    labels = [f"#{c}" for c in df["customer_id"]]
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    ax.bar(labels, df["ltv"], color="#22b8a3")
    ax.yaxis.set_major_formatter(FuncFormatter(money))
    ax.set_title("Top 10 Customers by Lifetime Value", color=INK)
    ax.set_ylabel("Lifetime spend")
    ax.set_xlabel("Customer ID")
    fig.savefig("charts/04_top_customers.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    chart_revenue_by_category()
    chart_monthly_trend()
    chart_channel_by_region()
    chart_top_customers()
    print("Saved 4 charts -> charts/")
