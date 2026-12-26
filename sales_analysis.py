import pandas as pd

df = pd.read_csv("data/Sample_Superstore.csv")

# Business statistics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()

print("===== SALES REPORT =====")
print("Total Sales:", total_sales)
print("Total Profit:", total_profit)
print("Total Orders:", total_orders)

# Sales by category
category_sales = df.groupby("Category")["Sales"].sum()

print("\n===== SALES BY CATEGORY =====")
print(category_sales)
# Calculate sales by region
region_sales = df.groupby("Region")["Sales"].sum()

print("\n===== SALES BY REGION =====")
print(region_sales)
# Find top 5 selling products
top_products = df.groupby("Product Name")["Sales"].sum()

top_products = top_products.sort_values(ascending=False).head(5)

print("\n===== TOP 5 SELLING PRODUCTS =====")
print(top_products)
import matplotlib.pyplot as plt

category_sales.plot(kind="bar", color="skyblue")

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("output/category_sales.png")
plt.show()
# Sales by Region chart

region_sales.plot(kind="bar", color="orange")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("output/region_sales.png")
plt.show()
# Convert Order Date into datetime format
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Extract month
df["Month"] = df["Order Date"].dt.month_name()

# Calculate monthly sales
monthly_sales = df.groupby("Month")["Sales"].sum()

print("\n===== MONTHLY SALES =====")
print(monthly_sales)
# Monthly Sales Chart

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("output/monthly_sales.png")
plt.show()
# Save analysis results

category_sales.to_csv("output/category_sales.csv")
region_sales.to_csv("output/region_sales.csv")
monthly_sales.to_csv("output/monthly_sales.csv")

print("\nAnalysis results saved successfully!")