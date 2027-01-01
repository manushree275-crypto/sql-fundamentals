# Week 3 – Day 2: DAX Basics

## Objective
To understand and implement DAX expressions in Power BI using measures and calculated columns.

## 1. Total Sales
```dax
Total Sales =
SUM('Sample - Superstore'[Sales])
```
**Explanation:** Calculates the total sales by adding all values in the Sales column.

## 2. CALCULATE – Technology Sales
```dax
Technology Sales =
CALCULATE(
    SUM('Sample - Superstore'[Sales]),
    'Sample - Superstore'[Category] = "Technology"
)
```
**Explanation:** Calculates total sales for the Technology category by applying a filter using CALCULATE().

## 3. Year-to-Date Sales
```dax
YTD Sales =
CALCULATE(
    SUM('Sample - Superstore'[Sales]),
    DATESYTD('Date'[Date])
)
```
**Explanation:** Calculates cumulative sales from the beginning of the year up to the selected date. Requires a related Date table.

## 4. Running Total
```dax
Running Total =
CALCULATE(
    SUM('Sample - Superstore'[Sales]),
    FILTER(
        ALL('Sample - Superstore'),
        'Sample - Superstore'[Order Date]
            <= EARLIER('Sample - Superstore'[Order Date])
    )
)
```
**Explanation:** Creates a calculated column that calculates cumulative sales based on Order Date.

## 5. Profit Margin %
```dax
Profit Margin % =
DIVIDE(
    'Sample - Superstore'[Profit],
    'Sample - Superstore'[Sales],
    0
) * 100
```
**Explanation:** Calculates profit margin as a percentage of sales using DIVIDE().

## 6. Context Transition

**Row Context:** Evaluates a formula for each individual row.

**Filter Context:** Evaluates calculations based on applied filters.

**Context Transition:** CALCULATE() converts row context into filter context.

## Conclusion
Practised DAX measures and calculated columns, including SUM(), CALCULATE(), DATESYTD(), EARLIER(), FILTER(), and DIVIDE(). Learned how row context, filter context, and context transition work in Power BI.