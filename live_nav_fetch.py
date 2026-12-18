
from pathlib import Path
import requests
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

funds = {
    "HDFC_Top_100_Direct": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

for fund_name, scheme_code in funds.items():
    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()
        metadata = result.get("meta", {})
        nav_data = result.get("data", [])

        if not nav_data:
            print(f"No NAV data found for {fund_name}")
            continue

        df = pd.DataFrame(nav_data)
        output_file = RAW_DIR / f"{fund_name}_NAV.csv"
        df.to_csv(output_file, index=False)

        print("\nFund:", fund_name)
        print("API scheme name:", metadata.get("scheme_name"))
        print("Scheme code:", scheme_code)
        print("NAV records:", len(df))
        print("Saved:", output_file)

    except requests.RequestException as error:
        print(f"API error for {fund_name}: {error}")
    except (ValueError, KeyError) as error:
        print(f"Data error for {fund_name}: {error}")

print("\nNAV fetching process completed.")
