# 🛒 E-Commerce Sales Analytics Pipeline

An end-to-end data project that takes a **messy raw CSV**, runs it through a
**Python ETL pipeline** into a **SQLite warehouse**, answers real business
questions with **SQL**, and visualizes the results with **matplotlib**.

Built to demonstrate the core workflow of a data analyst / data engineer:
**extract → clean → load → query → visualize → communicate.**

---

## 📊 Key Results

Analyzed **5,000 orders** from **1,435 customers** across 6 product categories and 3 sales channels.

| Metric | Value |
|---|---|
| Total revenue | **$1.73M** |
| Total orders | 5,000 |
| Average order value | $346.33 |
| Unique customers | 1,435 |

**Headline insight:** Electronics drives **64% of total revenue** ($1.11M) from just 29% of orders — a clear case for protecting that category and rethinking how the long tail (Books, Beauty) is merchandised.

---

## 📈 Visualizations

### Revenue by product category
Electronics dominates the mix — the single most important driver of the business.

![Revenue by category](charts/01_revenue_by_category.png)

### Monthly revenue trend (2024)
Revenue is seasonal, peaking in February and December with a dip in late summer.

![Monthly trend](charts/02_monthly_trend.png)

### Revenue by region & sales channel
Web and Mobile App split most revenue; Marketplace is a smaller third channel across all regions.

![Channel by region](charts/03_channel_by_region.png)

### Top 10 customers by lifetime value
A small group of repeat buyers contributes an outsized share of revenue.

![Top customers](charts/04_top_customers.png)

---

## 🧱 Tech Stack

- **Python** — pandas, numpy, matplotlib
- **SQL** — SQLite (window functions, aggregations, group-bys)
- **Tooling** — modular `src/` scripts, reproducible pipeline

---

## 📁 Project Structure

```
ecommerce-sales-analysis/
├── data/
│   └── raw_orders.csv        # messy raw export (input)
├── src/
│   ├── generate_data.py      # creates the synthetic raw dataset
│   ├── etl.py                # extract → clean → load to SQLite
│   └── visualize.py          # builds the charts
├── sql/
│   └── analysis.sql          # the business questions, in SQL
├── charts/                   # generated PNG charts
├── requirements.txt
└── README.md
```

---

## 🧹 What the ETL actually cleans

The raw file mimics a real-world export, and the pipeline handles each problem:

| Problem in raw data | Fix in `etl.py` |
|---|---|
| Prices stored as text (`"219.4"`) | `pd.to_numeric(..., errors="coerce")` |
| Mixed date formats (`01/15/2024` vs ISO) | `pd.to_datetime(..., format="mixed")` |
| Inconsistent casing / whitespace (`"  web  "`) | `.str.strip().str.title()` |
| Missing region values | filled with `"Unknown"` |
| 80 duplicate rows | `drop_duplicates()` |
| Unusable rows (no price/date) | dropped after coercion |

Result: **5,080 raw rows → 5,000 clean, analysis-ready rows.**

---

## ▶️ How to Run

```bash
# 1. install dependencies
pip install -r requirements.txt

# 2. generate the raw dataset
python src/generate_data.py

# 3. run the ETL pipeline (cleans + loads to SQLite)
python src/etl.py

# 4. build the charts
python src/visualize.py

# 5. (optional) run the SQL analysis
sqlite3 data/ecommerce.db < sql/analysis.sql
```

---

## 💡 What I'd do next

- Schedule the ETL to run on a cadence (cron / Airflow) for a true pipeline.
- Add data-quality tests (row counts, null checks) before load.
- Build the same dashboard in Power BI / Tableau for a business audience.
- Swap SQLite for Postgres to mirror a production warehouse.

---

*Dataset is synthetically generated (`generate_data.py`) — no real customer data is used.*
