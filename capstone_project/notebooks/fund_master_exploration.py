
import pandas as pd

df = pd.read_csv("data/raw/fund_master.csv")

print("DATASET OVERVIEW")
print("Shape:", df.shape)

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)

print("\nFIRST 10 ROWS")
print(df.head(10))

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

print("\nSUMMARY STATISTICS")
print(df.describe(include="all"))
