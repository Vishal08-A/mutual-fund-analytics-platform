
import requests

fund_names = [
    "SBI Large Cap",
    "ICICI Prudential Bluechip",
    "Nippon India Large Cap",
    "Axis Large Cap",
    "Kotak Large Cap"
]


for name in fund_names:
    response = requests.get(
        "https://api.mfapi.in/mf/search",
        params={"q": name},
        timeout=30
    )
    response.raise_for_status()

    print(f"\n{name}:")
    for scheme in response.json():
        scheme_name = scheme["schemeName"]
        print(scheme["schemeCode"], "-", scheme_name)
