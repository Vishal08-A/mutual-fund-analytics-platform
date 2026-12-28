
import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"

# Load datasets
fund = pd.read_csv(PROJECT_ROOT / "data/raw/fund_master.csv")
nav = pd.read_csv(PROJECT_ROOT / "data/processed/cleaned_nav_history.csv")
transactions = pd.read_csv(PROJECT_ROOT / "data/processed/cleaned_transactions.csv")
performance = pd.read_csv(PROJECT_ROOT / "data/processed/cleaned_performance.csv")

performance = performance[
    [
        "amfi_code",
        "return_1yr_pct",
        "return_3yr_pct",
        "return_5yr_pct",
        "benchmark_3yr_pct",
        "alpha",
        "beta",
        "sharpe_ratio",
        "sortino_ratio",
        "std_dev_ann_pct",
        "max_drawdown_pct",
        "aum_crore",
        "expense_ratio_pct",
        "morningstar_rating",
        "risk_grade"
    ]
]

aum = pd.read_csv(PROJECT_ROOT / "data/raw/aum_by_fund_house.csv")

# Convert dates to consistent format
nav["date"] = pd.to_datetime(nav["date"]).dt.strftime("%Y-%m-%d")
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
).dt.strftime("%Y-%m-%d")
aum["date"] = pd.to_datetime(aum["date"]).dt.strftime("%Y-%m-%d")

# Build date dimension
all_dates = set(nav["date"])
all_dates.update(transactions["transaction_date"])
all_dates.update(aum["date"])

dates = pd.DataFrame({"date": sorted(all_dates)})
dates["year"] = pd.to_datetime(dates["date"]).dt.year
dates["month"] = pd.to_datetime(dates["date"]).dt.month
dates["day"] = pd.to_datetime(dates["date"]).dt.day
dates["quarter"] = pd.to_datetime(dates["date"]).dt.quarter

# Prepare AUM data
aum["fund_house"] = aum["fund_house"].astype(str).str.strip()

# Connect to database
conn = sqlite3.connect(DB)
conn.execute("PRAGMA foreign_keys = ON")

try:
    with conn:
        fund.to_sql("dim_fund", conn, if_exists="append", index=False)
        dates.to_sql("dim_date", conn, if_exists="append", index=False)
        nav.to_sql("fact_nav", conn, if_exists="append", index=False)

        transactions.to_sql(
            "fact_transactions", conn, if_exists="append", index=False
        )

        performance.to_sql(
            "fact_performance", conn, if_exists="append", index=False
        )

        aum.to_sql("fact_aum", conn, if_exists="append", index=False)

    print("DATABASE LOADING COMPLETED")

except Exception as e:
    print("DATABASE LOADING FAILED")
    print("ERROR:", e)

finally:
    conn.close()
