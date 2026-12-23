
import requests
import pandas as pd
from pathlib import Path

schemes = {
    "SBI_Large_Cap": 119598,
    "ICICI_Prudential_Bluechip": 120586,
    "Nippon_India_Large_Cap": 118632,
    "Axis_Large_Cap": 120465,
    "Kotak_Large_Cap": 120152
}

output_dir = Path("data/raw")

for fund_name, code in schemes.items():
    print(f"\nFetching {fund_name}...")

    try:
        url = f"https://api.mfapi.in/mf/{code}"
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()
        actual_name = data["meta"]["scheme_name"]

        df = pd.DataFrame(data["data"])
        df["scheme_code"] = code
        df["scheme_name"] = actual_name

        output_file = output_dir / f"{fund_name}_{code}.csv"
        df.to_csv(output_file, index=False)

        print("Actual name:", actual_name)
        print("NAV records:", len(df))
        print("Saved:", output_file)

    except Exception as error:
        print(f"Failed for {fund_name}: {error}")

print("\nFetching process completed.")

