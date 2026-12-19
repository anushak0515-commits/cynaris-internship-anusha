import pandas as pd
from pathlib import Path
import great_expectations as gx

# Load dataset
project_root = Path(__file__).resolve().parents[2]
csv_path = project_root / "Week 2" / "Day 4" / "cleaned_dataset.csv"

df = pd.read_csv(csv_path)

# Create a Great Expectations context
context = gx.get_context()

# Create a Data Source
data_source = context.data_sources.add_pandas(
    name="sales_data_source"
)

# Create a Data Asset
data_asset = data_source.add_dataframe_asset(
    name="sales_data"
)

# Create a Batch Definition
batch_definition = data_asset.add_batch_definition_whole_dataframe(
    name="sales_batch"
)

# Load data into batch
batch = batch_definition.get_batch(
    batch_parameters={"dataframe": df}
)

# Define 8 expectations
expectations = [
    gx.expectations.ExpectColumnToExist(column="id"),
    gx.expectations.ExpectColumnToExist(column="product"),
    gx.expectations.ExpectColumnToExist(column="region"),
    gx.expectations.ExpectColumnValuesToNotBeNull(column="id"),
    gx.expectations.ExpectColumnValuesToNotBeNull(column="amount"),
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="amount", min_value=0
    ),
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="discount", min_value=0, max_value=1
    ),
    gx.expectations.ExpectColumnValuesToBeUnique(column="id")
]

# Validate dataset
results = []

for expectation in expectations:
    result = batch.validate(expectation)
    results.append(result)
    print("\nExpectation:", expectation)
    print("Success:", result.success)

# Summary
passed = sum(result.success for result in results)

print("\nGREAT EXPECTATIONS SUMMARY")
print("=" * 40)
print(f"Passed: {passed}/8")
print(f"Failed: {8 - passed}/8")

from html import escape

# Generate HTML validation report
report_path = Path(__file__).parent / "great_expectations_report.html"

report_rows = ""

for i, result in enumerate(results, start=1):
    status = "PASSED" if result.success else "FAILED"

    report_rows += f"""
    <tr>
        <td>Expectation {i}</td>
        <td>{status}</td>
    </tr>
    """

html_report = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Great Expectations Validation Report</title>
    <style>
        body {{ font-family: Arial; margin: 40px; }}
        table {{ border-collapse: collapse; width: 100%; }}
        th, td {{ border: 1px solid #ccc; padding: 12px; }}
        th {{ background-color: #eeeeee; }}
    </style>
</head>
<body>
    <h1>Great Expectations Validation Report</h1>
    <h2>Sales Dataset</h2>
    <p>Total expectations: 8</p>
    <p>Passed: {passed}</p>
    <p>Failed: {8 - passed}</p>
    <table>
        <tr>
            <th>Validation</th>
            <th>Status</th>
        </tr>
        {report_rows}
    </table>
</body>
</html>
"""

report_path.write_text(html_report, encoding="utf-8")

print("\nHTML report saved to:", report_path)