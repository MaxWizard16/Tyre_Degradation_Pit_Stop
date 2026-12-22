import requests
import pandas as pd

BASE_URL = "https://api.openf1.org/v1"

response = requests.get(f"{BASE_URL}/sessions",params={"year": 2025, "country_name": "United Arab Emirates", "session_name": "Race"}, timeout=30)
response.raise_for_status()
sessions = response.json()

if not sessions:
    raise ValueError("No matching session found")

session = sessions[0]
session_key = session["session_key"]

print(f"Session: {session['session_name']} at {session['circuit_short_name']}")
print(f"Session key : {session_key} ")

response = requests.get(f"{BASE_URL}/laps", params= {"session_key" : session_key}, timeout=60)
response.raise_for_status()
laps = response.json()

df = pd.DataFrame(laps)

print(f"\nDownloaded {len(df)} lap records")
print(df.columns)

df_clean = df[df['is_pit_out_lap'] == False].copy()

print(df.isnull().sum())

for driver_num in sorted(df_clean['driver_number'].unique()):
    driver_laps = df_clean[df_clean['driver_number'] == driver_num]
    print(f"Driver {driver_num} : {len(driver_laps)} laps,"
          f"best time : {driver_laps['lap_duration'].min():.3f}s")