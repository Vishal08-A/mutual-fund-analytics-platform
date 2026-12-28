import pandas as pd

df = pd.read_csv("data/raw/nav_history.csv")

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

df = df.dropna(subset=["amfi_code", "date", "nav"])
df = df[df["nav"] > 0]

df = df.drop_duplicates(subset=["amfi_code", "date"])
df = df.sort_values(["amfi_code", "date"])

df.to_csv("data/processed/cleaned_nav_history.csv", index=False)

print("NAV CLEANING COMPLETED")
print("Cleaned shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate records:", df.duplicated().sum())
print("Saved: data/processed/cleaned_nav_history.csv")