# Data Quality Scorecard — Sales Dataset

**Project:** Data Governance — Quality, Contracts & Great Expectations  
**Dataset:** cleaned_dataset.csv  
**Assessment:** Week 2 — Day 6

## 1. DAMA-DMBOK Quality Dimensions

| Dimension    | Assessment                                      | Recommendation                       |
| ------------ | ----------------------------------------------- | ------------------------------------ |
| Accuracy     | Checked amount and quantity for negative values | Verify values against source records |
| Completeness | Missing values checked using Pandas             | Monitor required fields              |
| Consistency  | Product and region values inspected             | Maintain standard naming             |
| Timeliness   | Earliest and latest sale dates checked          | Establish update schedules           |
| Validity     | Date and discount ranges checked                | Enforce validation rules             |
| Uniqueness   | Duplicate rows and IDs checked                  | Maintain unique sales IDs            |

## 2. Great Expectations Results

- Total expectations: 8
- Passed: 8
- Failed: 0
- Status: All eight checks passed on the original dataset.

## 3. Error Injection Test

Three intentional errors were introduced into a separate test copy.

| Injected error          | Detection result |
| ----------------------- | ---------------- |
| Negative amount         | Caught           |
| Discount greater than 1 | Caught           |
| Duplicate ID            | Caught           |

**Result:** 3 out of 3 injected errors detected.

## 4. Data Contract

Created `data_contract.yaml` defining:

- Producer and consumer responsibilities
- Column types and required fields
- Uniqueness and value constraints
- Data delivery format and frequency
- Failure-handling rules

## 5. PII Classification

- Sales attributes: Non-PII based on the available dataset context.
- Internal ID: Context-dependent; investigate whether it links to an individual.
- Recommended controls: Access restrictions, tokenisation where appropriate, encryption and role-based access.

## 6. Recommendations

1. Continue automated data-quality validation.
2. Monitor missing and duplicate values.
3. Standardise product and region naming.
4. Validate dates and numerical ranges.
5. Review identifier fields for possible personal-data links.
6. Maintain access controls and secure data sharing.

## 7. Conclusion

The original sales dataset passed all eight configured Great Expectations checks. The error-injection test successfully detected all three intentional quality issues. A YAML data contract and PII classification were also prepared to support reliable and responsible data usage.
