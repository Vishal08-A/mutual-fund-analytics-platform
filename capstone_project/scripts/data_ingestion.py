
import pandas as pd
from pathlib import Path

# Locate raw data folder
DATA_PATH = Path("data/raw")

# Find all CSV files
csv_files = list(DATA_PATH.glob("*.csv"))

print("Total CSV files:", len(csv_files))

# Load and inspect every dataset
for file in csv_files:

    print("\n" + "=" * 60)
    print("FILE:", file.name)
    print("=" * 60)

    df = pd.read_csv(file)

    print("\nShape:", df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:", df.duplicated().sum())
