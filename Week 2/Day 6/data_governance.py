from pathlib import Path
import pandas as pd
import numpy as np

# Find the project root folder
project_root = Path(__file__).resolve().parents[2]

# Load the cleaned dataset from Week 2 / Day 4
csv_path = project_root / "Week 2" / "Day 4" / "cleaned_dataset.csv"
df = pd.read_csv(csv_path)

print("DATASET:")
print(df)

print("\nDATASET INFORMATION:")
df.info()

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

print("\nCOLUMNS:")
print(df.columns.tolist())