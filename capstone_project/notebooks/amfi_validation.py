
import pandas as pd
import requests

df = pd.read_csv("data/raw/fund_master.csv")

results = []

for code in df["amfi_code"]:
    try:
        url = f"https://api.mfapi.in/mf/{int(code)}"
        response = requests.get(url, timeout=20)

        if response.status_code == 200:
            data = response.json()
            results.append({
                "amfi_code": code,
                "valid": True,
                "api_scheme_name": data["meta"]["scheme_name"]
            })
        else:
            results.append({
                "amfi_code": code,
                "valid": False,
                "api_scheme_name": None
            })

    except Exception:
        results.append({
            "amfi_code": code,
            "valid": False,
            "api_scheme_name": None
        })

validation_df = pd.DataFrame(results)

print("TOTAL SCHEMES:", len(validation_df))
print("VALID CODES:", validation_df["valid"].sum())
print("INVALID CODES:", (~validation_df["valid"]).sum())

validation_df.to_csv(
    "data/processed/amfi_validation.csv",
    index=False
)

print("Validation results saved.")
