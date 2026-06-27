import pandas as pd

# Load dataset
df = pd.read_csv("sales_data (1).csv")

# Display first 5 rows
print("=" * 50)
print("First 5 Rows")
print("=" * 50)
print(df.head())

# Dataset information
print("\nDataset Information")
print(df.info())

# Dataset shape
print("\nShape:", df.shape)

# Missing values
print("\nMissing Values")
print(df.isnull().sum())

# Remove missing values
df = df.dropna()

# Remove duplicate rows
df = df.drop_duplicates()

# Total Revenue
total_revenue = df["Total_Sales"].sum()

# Average Sale
average_sale = df["Total_Sales"].mean()

# Highest Sale
highest_sale = df["Total_Sales"].max()

# Lowest Sale
lowest_sale = df["Total_Sales"].min()

# Best Selling Product
best_product = df.groupby("Product")["Quantity"].sum().idxmax()

print("\n" + "=" * 50)
print("SALES REPORT")
print("=" * 50)

print(f"Total Revenue      : ₹{total_revenue:,.2f}")
print(f"Average Sale       : ₹{average_sale:,.2f}")
print(f"Highest Sale       : ₹{highest_sale:,.2f}")
print(f"Lowest Sale        : ₹{lowest_sale:,.2f}")
print(f"Best Selling Product: {best_product}")

print("\nRevenue by Product")
print(df.groupby("Product")["Total_Sales"].sum())

print("\nRevenue by Region")
print(df.groupby("Region")["Total_Sales"].sum())

print("\nAnalysis Completed Successfully!")