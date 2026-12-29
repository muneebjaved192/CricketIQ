
import json
import os
import glob

folder = r"D:\3rd semester\CricketIQ\dataset\psl_match_data"

files = glob.glob(os.path.join(folder, "*.json"))

print("Total JSON files:", len(files))

# Read first JSON file
with open(files[0], "r", encoding="utf-8") as f:
    data = json.load(f)

print("\nJSON Main Sections:")
print(list(data.keys()))

# Match information
info = data["info"]

print("\nMatch Information:")
print("Dates:", info.get("dates"))
print("Teams:", info.get("teams"))
print("Venue:", info.get("venue"))
print("Toss:", info.get("toss"))
print("Outcome:", info.get("outcome"))

print("\nJSON inspection completed!")
