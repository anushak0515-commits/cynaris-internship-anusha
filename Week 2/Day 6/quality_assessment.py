import pandas as pd
from pathlib import Path

# Load dataset
project_root = Path(__file__).resolve().parents[2]
csv_path = project_root / "Week 2" / "Day 4" / "cleaned_dataset.csv"

df = pd.read_csv(csv_path)

print("DATA QUALITY ASSESSMENT")
print("=" * 40)

# 1. Accuracy
print("\n1. ACCURACY")
print("Check: Are amount and quantity values valid?")
print("Negative amounts:", (df["amount"] < 0).sum())
print("Negative quantities:", (df["quantity"] < 0).sum())

# 2. Completeness
print("\n2. COMPLETENESS")
print("Missing values:")
print(df.isnull().sum())

# 3. Consistency
print("\n3. CONSISTENCY")
print("Unique regions:", df["region"].unique())
print("Unique products:", df["product"].unique())

# 4. Timeliness
print("\n4. TIMELINESS")
df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")
print("Earliest sale date:", df["sale_date"].min())
print("Latest sale date:", df["sale_date"].max())

# 5. Validity
print("\n5. VALIDITY")
print("Invalid dates:", df["sale_date"].isna().sum())
print("Invalid discounts:", ((df["discount"] < 0) | (df["discount"] > 1)).sum())

# 6. Uniqueness
print("\n6. UNIQUENESS")
print("Duplicate rows:", df.duplicated().sum())
print("Duplicate IDs:", df["id"].duplicated().sum())