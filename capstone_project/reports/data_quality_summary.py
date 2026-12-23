
import pandas as pd
from pathlib import Path

data_path = Path("data/raw")
results = []

for file in data_path.glob("*.csv"):
    try:
        df = pd.read_csv(file)

        results.append({
            "file_name": file.name,
            "rows": df.shape[0],
            "columns": df.shape[1],
            "missing_values": int(df.isnull().sum().sum()),
            "duplicate_rows": int(df.duplicated().sum())
        })

    except Exception as error:
        print(f"Could not read {file.name}: {error}")

summary = pd.DataFrame(results)

print("\nDATA QUALITY SUMMARY")
print(summary.to_string(index=False))

output_path = Path("data/processed/data_quality_summary.csv")
summary.to_csv(output_path, index=False)

print("\nReport saved to:", output_path)
