import requests
import pandas as pd
import os

os.makedirs("data/raw", exist_ok=True)

schemes = {
    "HDFC_Top100":     125497,
    "SBI_Bluechip":    119551,
    "ICICI_Bluechip":  120503,
    "Nippon_LargeCap": 118632,
    "Axis_Bluechip":   119092,
    "Kotak_Bluechip":  120841
}

for name, code in schemes.items():
    try:
        url = f"https://api.mfapi.in/mf/{code}"
        response = requests.get(url)
        data = response.json()
        df = pd.DataFrame(data['data'])
        df.to_csv(f"data/raw/{name}_nav.csv", index=False)
        print(f"Saved: {name} — {len(df)} records")
    except Exception as e:
        print(f"Error fetching {name}: {e}")