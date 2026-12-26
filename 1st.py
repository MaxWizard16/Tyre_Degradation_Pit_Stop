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

response = requests.get(f"{BASE_URL}/stints", params={"session_key": session_key}, timeout=60)
response.raise_for_status()

stints = response.json()
df_stints = pd.DataFrame(stints)

print("STINT DATA:")
print(df_stints.shape)
print(df_stints.columns)
print(df_stints.head(10))
print(df_stints.isnull().sum())

df_merged = df.merge(df_stints, on=["meeting_key", "session_key", "driver_number"], how="left")
print("Original lap dataset:", df.shape)
print("Merged Dataset:", df_merged.shape)
print(df_merged.columns)
print(df_merged[df_merged["driver_number"] == 1][["driver_number", "lap_number", "stint_number", "lap_start", "lap_end", "compound"]].head(15))

mask = ((df_merged["lap_number"] >= df_merged["lap_start"]) & (df_merged["lap_number"] <= df_merged["lap_end"]))
df_master = df_merged[mask].copy()

print("Before filtering:", df_merged.shape)
print("After filtering", df_master.shape)

lap_keys = ["meeting_key", "session_key", "driver_number", "lap_number"]

print("Original laps:", len(df))
print("Matched laps:", len(df_master))
print("Duplicate laps:", df_master.duplicated(subset=lap_keys).sum())
print("Missing Original laps:", len(df[lap_keys].merge(df_master[lap_keys].drop_duplicates(), on=lap_keys, how="left", indicator=True).query('_merge == "left_only"')))
print("Missing Compounds:", df_master["compound"].isnull().sum())

df_master["tyre_age"] = (df_master["tyre_age_at_start"] + df_master["lap_number"] - df_master["lap_start"] +1)

print("\nTYRE AGE STATISTICS:")
print(df_master["tyre_age"].describe())
print("Invalid tyre ages:", (df_master["tyre_age"] <=0 ).sum())
print("Missing tyre ages:", df_master["tyre_age"].isnull().sum())

driver_1 = df_master[df_master["driver_number"] == 1]
print(driver_1[driver_1["lap_number"].between(20,28)][["driver_number", "lap_number", "stint_number", "compound", "tyre_age_at_start", "tyre_age", "lap_duration"]].to_string(index=False))

df_master = df_master.sort_values(by=["driver_number", "lap_number"]).reset_index(drop=True)
df_master.to_csv("abu_dhabi_2025_master.csv", index=False)
print("Master dataset saved:", df_master.shape)