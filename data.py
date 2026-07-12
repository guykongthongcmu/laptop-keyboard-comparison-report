"""
Clean the laptop keyboard test CSV and print summary statistics.

Steps:
1. Load CSV
2. Strip "%" from Accuracy and convert to numeric
3. Compute mean/std/min/max for WPM and Accuracy
4. Print a quick summary
5. Save cleaned CSV for others to use
"""

import pandas as pd

INPUT_PATH = "data/Laptop Keyboard Performance Data Cleaned.csv"
OUTPUT_PATH = "data/dataCleaned.csv"

# 1. Load CSV
df = pd.read_csv(INPUT_PATH)

# 2. Clean Accuracy column: remove "%" and convert to float
df["Accuracy"] = df["Accuracy"].astype(str).str.replace("%", "", regex=False).astype(float)
df["WPM"] = df["WPM"].astype(float)

# 3 & 4. Summary stats
print("=== Overall summary ===")
print(df[["WPM", "Accuracy"]].describe().round(2))

print("\n=== Mean / Std / Min / Max by Device ===")
summary = df.groupby("Device")[["WPM", "Accuracy"]].agg(["mean", "std", "min", "max"]).round(2)
print(summary)

print("\n=== Mean / Std / Min / Max by Device x Task ===")
summary2 = df.groupby(["Device", "Task"])[["WPM", "Accuracy"]].agg(["mean", "std", "min", "max"]).round(2)
print(summary2)

# 5. Save cleaned CSV
df.to_csv(OUTPUT_PATH, index=False)
print(f"\nCleaned file saved to: {OUTPUT_PATH}")