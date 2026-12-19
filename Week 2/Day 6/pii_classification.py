import pandas as pd
from pathlib import Path

# Load dataset
project_root = Path(__file__).resolve().parents[2]
csv_path = project_root / "Week 2" / "Day 4" / "cleaned_dataset.csv"

df = pd.read_csv(csv_path)

print("PII CLASSIFICATION REPORT")
print("=" * 45)

# Define classification
classification = {
    "id": "Internal Identifier - Not necessarily PII",
    "product": "Non-PII",
    "region": "Non-PII",
    "amount": "Non-PII",
    "sale_date": "Non-PII",
    "quantity": "Non-PII",
    "discount": "Non-PII"
}

for column, category in classification.items():
    print(f"{column}: {category}")

print("\nDATA PROTECTION RECOMMENDATIONS")
print("=" * 45)

recommendations = [
    "Restrict access to internal identifiers.",
    "Use tokenisation if IDs can be linked to individuals.",
    "Remove personal details before sharing datasets.",
    "Apply role-based access control.",
    "Encrypt sensitive data during storage and transfer."
]

for recommendation in recommendations:
    print("-", recommendation)