
import pandas as pd
import os

# Create output folder
os.makedirs("outputs", exist_ok=True)

# Load datasets
detail = pd.read_csv("dataset/Details.csv")
netflix = pd.read_csv("dataset/netflix_titles.csv")

# Business KPIs
total_revenue = detail["Amount"].sum()
total_profit = detail["Profit"].sum()
total_quantity = detail["Quantity"].sum()
profit_margin = (total_profit / total_revenue) * 100

print("========== BUSINESS KPIs ==========")
print("Total Revenue:", total_revenue)
print("Total Profit:", total_profit)
print("Total Quantity:", total_quantity)
print("Profit Margin:", round(profit_margin, 2), "%")

# Category analysis
category = detail.groupby("Category")["Amount"].sum().reset_index()

print("\n========== CATEGORY REVENUE ==========")
print(category)

# Sub-category analysis
subcategory = detail.groupby("Sub-Category")["Amount"].sum().reset_index()

print("\n========== SUB-CATEGORY REVENUE ==========")
print(subcategory)

# Category profit
category_profit = detail.groupby("Category")["Profit"].sum().reset_index()

# KPI summary
kpi = pd.DataFrame({
    "KPI": ["Total Revenue", "Total Profit", "Total Quantity", "Profit Margin (%)"],
    "Value": [total_revenue, total_profit, total_quantity, round(profit_margin, 2)]
})

# Export Excel workbook
output_path = os.path.join("outputs", "analysis_workbook.xlsx")

with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
    kpi.to_excel(writer, sheet_name="KPI Summary", index=False)
    detail.to_excel(writer, sheet_name="Raw Data", index=False)
    category.to_excel(writer, sheet_name="Category Revenue", index=False)
    subcategory.to_excel(writer, sheet_name="Subcategory Revenue", index=False)
    category_profit.to_excel(writer, sheet_name="Category Profit", index=False)
    netflix.to_excel(writer, sheet_name="Netflix Data", index=False)

print("\nExcel workbook generated successfully!")
print("Saved at:", os.path.abspath(output_path))
