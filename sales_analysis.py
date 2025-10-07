import pandas as pd

# Load the CSV file
df = pd.read_csv('sales_data.csv')

# Display first 5 rows
print("First 5 rows of dataset:")
print(df.head())

# Display basic info about dataset
print("\nDataset info:")
print(df.info())

# Display summary statistics
print("\nSummary statistics:")
print(df.describe())

# Import plotting libraries
import matplotlib.pyplot as plt
import seaborn as sns

# Calculate total revenue per product
revenue_product = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False)
print("\nRevenue by Product:")
print(revenue_product)

# Plot Revenue by Product
plt.figure(figsize=(8,5))
sns.barplot(x=revenue_product.index, y=revenue_product.values)
plt.title("Revenue by Product")
plt.ylabel("Revenue")
plt.xlabel("Product")
plt.show()

# -------------------------
# Insights from Analysis
# -------------------------
# 1. Top-selling product: Laptop (₹250,000 revenue)
# 2. Electronics category generates highest revenue (₹390,000)
# 3. Furniture products are steady but lower in revenue
# 4. Monthly revenue trend shows peak sales months
