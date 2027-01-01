import pandas as pd
import requests

df = pd.read_csv("abu_dhabi_2025_master.csv")

print("Original Dataset:", df.shape)
print("First laps:", (df["lap_number"] == 1).sum())
print("Pit-out laps:", df["is_pit_out_lap"].sum())
print("Missing lap durations:", df["lap_duration"].isnull().sum())
print("Invalid lap duration:", (df["lap_duration"] <= 0).sum())

df_clean = df.copy()
exclusion_counts = {}
before = len(df_clean)
df_clean = df_clean[df_clean["lap_number"] != 1].copy()
exclusion_counts["First laps"] = before-len(df_clean)
before = len(df_clean)
df_clean = df_clean[df_clean["is_pit_out_lap"] == False].copy()
exclusion_counts["Pit-out laps"] = before - len(df_clean)
before = len(df_clean)
df_clean = df_clean.dropna(subset=["lap_duration"])
exclusion_counts["Missing lap durations"] = before - len(df_clean)
before = len(df_clean)
df_clean = df_clean[df_clean["lap_duration"] > 0].copy()
exclusion_counts["Invalid lap durations"] = before - len(df_clean)

BASE_URL = "https://api.openf1.org/v1"

session_key = int(df["session_key"].iloc[0])
response = requests.get(f"{BASE_URL}/pit", params={"session_key" : session_key}, timeout=60)
response.raise_for_status()
df_pits = pd.DataFrame(response.json())

print("\nPit Stop Data:")
print(df_pits.shape)
print(df_pits.columns)
print(df_pits.head(10).to_string(index=False))

lap_keys = ["meeting_key", "session_key", "driver_number", "lap_number"]
for offset in [-1, 0, 1]:
    pit_check = df_pits[lap_keys].copy()
    pit_check["lap_number"] += offset
    comparison = pit_check.merge(df[lap_keys + ["lap_duration", "is_pit_out_lap", "stint_number", "lap_end"]], on= lap_keys, how="left", validate="many_to_one")

    print(f"\nLap Offset: {offset}")
    print("Matched laps:", comparison["lap_duration"].notna().sum())
    print("Pit-out laps:", comparison["is_pit_out_lap"].eq(True).sum())
    print("Average duration:", comparison["lap_duration"].mean())
    print("Stint-ending laps:", (comparison["lap_number"] == comparison["lap_end"]).sum())

print("\nData Cleaning Report:")

for reason, count in exclusion_counts.items():
    print(f"{reason}: {count}")

print("\nOriginal laps:", len(df))
print("Remaining laps:", len(df_clean))
print("Total removed:", len(df) - len(df_clean))
print(f"Data retained: {len(df_clean)/len(df)*100:.2f}%")