
import pandas as pd

# Load dataset
df = pd.read_csv("Week 1/Day 3/sales_day3.csv")

print("Original Dataset:")
print(df.head())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Before cleaning
rows_before = len(df)
missing_before = df.isnull().sum().sum()
duplicates_before = df.duplicated().sum()

# Fill missing values
df["discount"] = df["discount"].fillna(df["discount"].median())

# Remove duplicates
df = df.drop_duplicates()

# Standardize text values
df["product"] = df["product"].str.strip().str.title()
df["region"] = df["region"].str.strip().str.title()

# Convert date column
df["sale_date"] = pd.to_datetime(df["sale_date"])

# Detect and cap outliers using IQR
outlier_counts = {}

for column in ["amount", "quantity", "discount"]:
    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)
    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outliers = (df[column] < lower) | (df[column] > upper)
    outlier_counts[column] = int(outliers.sum())

    df[column] = df[column].clip(lower, upper)

# After cleaning
rows_after = len(df)
missing_after = df.isnull().sum().sum()
duplicates_after = df.duplicated().sum()

print("\nCleaned Dataset:")
print(df)

print("\nData Quality Comparison:")
print("Rows:", rows_before, "->", rows_after)
print("Missing values:", missing_before, "->", missing_after)
print("Duplicates:", duplicates_before, "->", duplicates_after)
print("Outliers:", outlier_counts)

# Save cleaned dataset
df.to_csv("Week 2/Day 4/cleaned_dataset.csv", index=False)

# Save cleaning log
log = f"""# Data Cleaning Log

Rows: {rows_before} -> {rows_after}
Missing values: {missing_before} -> {missing_after}
Duplicates: {duplicates_before} -> {duplicates_after}
Outliers: {outlier_counts}

Status: Completed
"""

with open("Week 2/Day 4/cleaning_log.md", "w", encoding="utf-8") as file:
    file.write(log)

print("\nData cleaning completed successfully!")
