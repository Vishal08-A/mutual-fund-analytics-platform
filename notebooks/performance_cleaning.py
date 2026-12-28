import pandas as pd

# Load raw performance data
df = pd.read_csv("data/raw/scheme_performance (1).csv")

# Standardize text columns
text_columns = [
    "scheme_name", "fund_house", "category", "plan", "risk_grade"
]

for col in text_columns:
    df[col] = df[col].str.strip()

# Convert numeric columns
numeric_columns = [
    "return_1yr_pct", "return_3yr_pct", "return_5yr_pct",
    "benchmark_3yr_pct", "alpha", "beta", "sharpe_ratio",
    "sortino_ratio", "std_dev_ann_pct", "max_drawdown_pct",
    "aum_crore", "expense_ratio_pct", "morningstar_rating"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove duplicate records
df = df.drop_duplicates(subset=["amfi_code"])

# Remove records missing essential fields
df = df.dropna(
    subset=["amfi_code", "scheme_name", "return_1yr_pct"]
)

# Save cleaned dataset
df.to_csv(
    "data/processed/cleaned_performance.csv",
    index=False
)

print("PERFORMANCE CLEANING COMPLETED")
print("Cleaned shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Saved: data/processed/cleaned_performance.csv")