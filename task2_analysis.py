
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load Sales Dataset
df = pd.read_csv("sales_data.csv")

# Convert Order_Date into datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Calculate Total Sales
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

# Display Dataset Information
print("\n========== SALES DATA ANALYSIS ==========")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

# 1. Total Revenue
total_sales = df["Total_Sales"].sum()
print("\nTotal Revenue: Rs.", total_sales)

# 2. Total Orders
total_orders = df["Order_ID"].nunique()
print("Total Orders:", total_orders)

# 3. Average Order Value
average_order_value = total_sales / total_orders
print("Average Order Value: Rs.", round(average_order_value, 2))

# 4. Top Selling Products
top_products = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)

print("\nTop Selling Products:")
print(top_products)

# 5. Category-wise Sales
category_sales = df.groupby("Category")["Total_Sales"].sum()

print("\nCategory-wise Sales:")
print(category_sales)

# 6. Region-wise Sales
region_sales = df.groupby("Region")["Total_Sales"].sum()

print("\nRegion-wise Sales:")
print(region_sales)

# 7. Monthly Sales
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
monthly_sales = df.groupby("Month")["Total_Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Create Output Folder
os.makedirs("outputs", exist_ok=True)

# Save Analysis Report
with open("outputs/sales_analysis_report.txt", "w") as file:
    file.write("SALES DATA ANALYSIS REPORT\n")
    file.write("==========================\n\n")
    file.write(f"Total Revenue: Rs. {total_sales}\n")
    file.write(f"Total Orders: {total_orders}\n")
    file.write(f"Average Order Value: Rs. {average_order_value:.2f}\n\n")
    file.write("Top Selling Products:\n")
    file.write(top_products.to_string())
    file.write("\n\nCategory-wise Sales:\n")
    file.write(category_sales.to_string())
    file.write("\n\nRegion-wise Sales:\n")
    file.write(region_sales.to_string())
    file.write("\n\nMonthly Sales:\n")
    file.write(monthly_sales.to_string())

print("\nAnalysis report saved successfully!")

# Create Sales Chart
category_sales.plot(kind="bar", title="Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales (Rs.)")
plt.tight_layout()
plt.savefig("outputs/category_sales.png")
plt.show()

print("\nTASK 2 ANALYSIS COMPLETED SUCCESSFULLY!")



# Region-wise Sales Chart
plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar", title="Region-wise Sales Performance")
plt.xlabel("Region")
plt.ylabel("Total Sales (Rs.)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/region_sales.png")
plt.show()

# Monthly Sales Chart
plt.figure(figsize=(8, 5))
monthly_sales.plot(kind="line", marker="o", title="Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales (Rs.)")
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/monthly_sales.png")
plt.show()

print("All Sales Charts Generated Successfully!")