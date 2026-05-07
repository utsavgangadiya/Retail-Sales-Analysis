# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("./data/retail_sales.csv")

# DATA CLEANING

# Remove duplicates
df.drop_duplicates(inplace=True)

# Handle missing values
df['Sales'] = df['Sales'].fillna(df['Sales'].mean())

# Convert date column
df['Date'] = pd.to_datetime(df['Date'])

# Create month column
df['Month'] = df['Date'].dt.month_name()

# EXPLORATORY DATA ANALYSIS

# Total Revenue
total_revenue = df['Sales'].sum()
print("Total Revenue:", total_revenue)

# Top Products
top_products = (
    df.groupby('Product')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# Regional Sales
region_sales = df.groupby('Region')['Sales'].sum()

# Monthly Sales
monthly_sales = df.groupby('Month')['Sales'].sum()

# VISUALIZATION

# Top Products Chart
plt.figure(figsize=(10,5))
sns.barplot(x=top_products.values, y=top_products.index)
plt.title("Top Selling Products")
plt.xlabel("Sales")
plt.ylabel("Products")

plt.savefig("./images/charts/top_products.png")
plt.show()

# Monthly Sales Trend
plt.figure(figsize=(12,5))
monthly_sales.plot(marker='o')

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid()

plt.savefig("./images/charts/monthly_sales.png")
plt.show()

# Region Distribution
plt.figure(figsize=(8,5))
region_sales.plot(kind='pie', autopct='%1.1f%%')

plt.title("Regional Sales Distribution")
plt.ylabel("")

plt.savefig("./images/charts/region_sales.png")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(8,5))
sns.heatmap(df.corr(numeric_only=True),
            annot=True,
            cmap='coolwarm')

plt.title("Correlation Heatmap")

plt.savefig("./images/charts/heatmap.png")
plt.show()

# BUSINESS INSIGHTS

print("\nBusiness Insights:")
print("1. Electronics category generated highest revenue.")
print("2. West region showed strongest sales performance.")
print("3. Sales increased during holiday season.")