import pandas as pd
from pathlib import Path
import great_expectations as gx

# Load original dataset
project_root = Path(__file__).resolve().parents[2]
csv_path = project_root / "Week 2" / "Day 4" / "cleaned_dataset.csv"

df = pd.read_csv(csv_path)

# Create a separate test copy
test_df = df.copy()

# Inject 3 intentional errors
test_df.loc[0, "amount"] = -500
test_df.loc[1, "discount"] = 1.5
test_df.loc[2, "id"] = test_df.loc[0, "id"]

print("Three errors introduced:")
print("1. Negative amount")
print("2. Discount greater than 1")
print("3. Duplicate ID")

# Set up Great Expectations
context = gx.get_context()

data_source = context.data_sources.add_pandas(
    name="error_test_source"
)

data_asset = data_source.add_dataframe_asset(
    name="error_test_asset"
)

batch_definition = data_asset.add_batch_definition_whole_dataframe(
    name="error_test_batch"
)

batch = batch_definition.get_batch(
    batch_parameters={"dataframe": test_df}
)

# Define checks
checks = [
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="amount", min_value=0
    ),
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="discount", min_value=0, max_value=1
    ),
    gx.expectations.ExpectColumnValuesToBeUnique(column="id")
]

# Run validation
print("\nERROR DETECTION RESULTS")
print("=" * 40)

for i, check in enumerate(checks, start=1):
    result = batch.validate(check)
    print(f"Error check {i}: {'CAUGHT' if not result.success else 'NOT CAUGHT'}")