import pandas as pd

df = pd.read_csv("data/raw/scheme_performance (1).csv")

print("SHAPE:", df.shape)
print("\nCOLUMNS:")
print(df.columns.tolist())

print("\nDATA TYPES:")
print(df.dtypes)

print("\nFIRST 10 RECORDS:")
print(df.head(10))

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATES:")
print(df.duplicated().sum())