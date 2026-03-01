# ================================
# Retail Sales Analysis (Intern Project)
# ================================

import pandas as pd
import matplotlib.pyplot as plt

# 1. Load Dataset
df = pd.read_csv("sales.csv")

# 2. Data Cleaning & Preparation
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Revenue"] = df["Quantity"] * df["Unit_Price"]
df["Month"] = df["Order_Date"].dt.month

print("Dataset Loaded Successfully")
print(df.head())

# 3. KPI Calculations

# Total Revenue
total_revenue = df["Revenue"].sum()

# Total Orders
total_orders = df["Order_ID"].nunique()

# Average Order Value
aov = total_revenue / total_orders

print("\n===== KPI SUMMARY =====")
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Average Order Value (AOV): ₹{aov:,.2f}")

# 4. Regional Analysis
region_sales = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)

print("\n===== Revenue by Region =====")
print(region_sales)

# 5. Top Products
product_sales = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)

print("\n===== Top 5 Products =====")
print(product_sales.head())

# 6. Monthly Sales Trend
monthly_sales = df.groupby("Month")["Revenue"].sum()

plt.figure()
monthly_sales.plot()
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()

# 7. Bar Chart – Top Products
plt.figure()
product_sales.head().plot(kind='bar')
plt.title("Top 5 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.show()

print("\nAnalysis Completed Successfully.")
