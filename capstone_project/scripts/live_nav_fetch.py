
import requests
import pandas as pd
from pathlib import Path

# API URL
scheme_code = "125497"
url = f"https://api.mfapi.in/mf/{scheme_code}"

# Send API request
response = requests.get(url, timeout=30)

# Check response
response.raise_for_status()

# Convert JSON into Python dictionary
data = response.json()

# Extract scheme information
print("Scheme Name:", data["meta"]["scheme_name"])
print("Scheme Code:", data["meta"]["scheme_code"])

# Extract NAV records
nav_data = data["data"]

# Convert into DataFrame
df = pd.DataFrame(nav_data)

# Save as CSV
output_path = Path("data/raw/live_nav_125497.csv")
df.to_csv(output_path, index=False)

print("\nNAV data fetched successfully!")
print("Total records:", len(df))
print("Saved to:", output_path)

print("\nFirst 5 records:")
print(df.head())



import requests
import pandas as pd
from pathlib import Path

schemes = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

output_dir = Path("data/raw")
output_dir.mkdir(parents=True, exist_ok=True)

for fund_name, code in schemes.items():

    print(f"\nFetching {fund_name}...")

    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        actual_name = data["meta"]["scheme_name"]
        df = pd.DataFrame(data["data"])

        df["scheme_code"] = code
        df["scheme_name"] = actual_name

        file_path = output_dir / f"{fund_name}_{code}.csv"
        df.to_csv(file_path, index=False)

        print("Actual scheme:", actual_name)
        print("Records:", len(df))
        print("Saved:", file_path)

    except Exception as e:
        print(f"Failed for {fund_name}: {e}")

print("\nFive-scheme NAV fetching completed.")

