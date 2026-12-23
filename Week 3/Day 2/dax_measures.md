# Week 3 – Day 2: DAX Basics

Project: Sales Performance KPI Dashboard

1. Total Revenue

dax
Total Revenue =
SUM('clean_data'[Amount])

Explanation:Calculates the total revenue by adding all sales amounts.

2. Average Order Value

dax
Average Order Value =
DIVIDE(
SUM('clean_data'[Amount]),
DISTINCTCOUNT('clean_data'[ID])
)

Explanation:Calculates average revenue per unique order.

3. Year-over-Year Growth

dax
YoY Growth % =
DIVIDE(
[CY Rev] - [PY Rev],
[PY Rev]
)

Explanation:Compares current-year revenue with previous-year revenue.

4. Month-over-Month Growth

dax
MoM Growth % =
VAR CurrentMonthRevenue =
SUM('clean_data'[Amount])
VAR PreviousMonthRevenue =
CALCULATE(
SUM('clean_data'[Amount]),
DATEADD('clean_data'[Sale Date], -1, MONTH)
)
RETURN
DIVIDE(
CurrentMonthRevenue - PreviousMonthRevenue,
PreviousMonthRevenue
)

Explanation:Calculates monthly revenue growth compared with the previous month.

5. Top Product

dax
Top Product =
VAR ProductRanking =
TOPN(
1,
SUMMARIZE(
'clean_data',
'clean_data'[Product],
"ProductRevenue", SUM('clean_data'[Amount])
),
[ProductRevenue],
DESC
)
RETURN
CONCATENATEX(
ProductRanking,
'clean_data'[Product],
", "
)

Explanation:Identifies the product with the highest total revenue.

---

Additional Practical Exercises

Calculated Column – Discount Amount

dax
Discount Amount =
'clean_data'[Amount] \* 'clean_data'[Discount]

Explanation:Calculates the discount value for each individual sale.

CALCULATE – North Revenue

dax
North Revenue =
CALCULATE(
SUM('clean_data'[Amount]),
'clean_data'[Region] = "North"
)

Explanation:Calculates revenue after applying a North region filter.

Running Total

dax
Running Total =
CALCULATE(
SUM('clean_data'[Amount]),
FILTER(
ALL('clean_data'[Sale Date]),
'clean_data'[Sale Date]
<= MAX('clean_data'[Sale Date])
)
)

Explanation:Calculates cumulative revenue over time.

---

DAX Concepts

Measure:A dynamic calculation evaluated according to the current filter context.

Calculated Column:A column calculated separately for each row.

Row Context:Refers to the current row being evaluated.

Filter Context:The filters affecting a calculation.

Context Transition:CALCULATE can convert row context into filter context.

---

KPI Dashboard Results

| KPI                 |               Result |
| ------------------- | -------------------: |
| Total Revenue       |             ₹587,000 |
| Average Order Value |           ₹48,916.67 |
| Top Product         |               Laptop |
| North Revenue       |             ₹162,000 |
| YoY Growth          | Blank (no 2025 data) |

Conclusion

Completed the Week 3 Day 2 DAX Basics practical using Power BI. Created measures, calculated columns, a running total, regional revenue calculations and KPI scorecards.
