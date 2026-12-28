import pandas as pd

# Load original data
df = pd.read_csv("data/raw/investor_transactions.csv")

# Standardize column values
df["transaction_type"] = (
    df["transaction_type"].str.strip().str.title()
)

# Convert date and amount
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce"
)

df["amount_inr"] = pd.to_numeric(
    df["amount_inr"], errors="coerce"
)

# Remove invalid records
df = df.dropna(
    subset=["investor_id", "transaction_date",
            "amfi_code", "transaction_type", "amount_inr"]
)

df = df[df["amount_inr"] > 0]

# Remove duplicate transactions
df = df.drop_duplicates(
    subset=["investor_id", "transaction_date",
            "amfi_code", "transaction_type", "amount_inr"]
)

# Sort transactions
df = df.sort_values("transaction_date")

# Save cleaned data
df.to_csv(
    "data/processed/cleaned_transactions.csv",
    index=False
)

# Validation
print("TRANSACTION CLEANING COMPLETED")
print("Cleaned shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Saved: data/processed/cleaned_transactions.csv")