# Data Cleaning Log – Week 2 Day 4

## Dataset
Details.csv

## Cleaning Operations Performed

1. **Missing Values:** Identified missing values using `isnull().sum()` and examined appropriate imputation strategies.
2. **Duplicates:** Checked duplicate records using `duplicated()`. No duplicate rows were found.
3. **Outliers:** Detected potential outliers in Amount, Profit and Quantity using the IQR method. Applied IQR capping.
4. **String Standardisation:** Removed unwanted spaces and standardised text casing in Category, Sub-Category and PaymentMode.
5. **Payment Mode:** Standardised COD, EMI and UPI formatting.

## Tools Used
- Python
- Pandas
- NumPy
- Jupyter Notebook

## Output
cleaned_dataset.csv
