import pandas as pd

# Load the CSV dataset
df = pd.read_csv("sales_data.csv")

# Inspect the dataset
print("First 5 rows:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

# Clean missing data
# Fill missing Quantity with 0
df["Quantity"] = df["Quantity"].fillna(0)

# Convert Quantity and Price to numeric values
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Remove rows where important values are missing or incorrect
df = df.dropna(subset=["Product", "Category", "Price", "City"])

# Create a new column for total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\nCleaned data:")
print(df)

# Filtering
print("\nSales greater than 5000:")
high_sales = df[df["Total_Sales"] > 5000]
print(high_sales[["Product", "City", "Total_Sales"]])

# Grouping and aggregation
print("\nTotal sales by category:")
category_sales = df.groupby("Category")["Total_Sales"].sum()
print(category_sales)

print("\nTotal quantity sold by product:")
product_quantity = df.groupby("Product")["Quantity"].sum()
print(product_quantity)

# City-wise sales
print("\nTotal sales by city:")
city_sales = df.groupby("City")["Total_Sales"].sum()
print(city_sales)

# Find best-selling category
best_category = category_sales.idxmax()
best_category_sales = category_sales.max()

# Find best-selling product
best_product = product_quantity.idxmax()
best_product_quantity = product_quantity.max()

# Simple insights
print("\n--- INSIGHTS ---")
print(
    f"The category with the highest sales is {best_category} "
    f"with total sales of Rs. {best_category_sales:.2f}."
)

print(
    f"The product with the highest quantity sold is {best_product} "
    f"with {best_product_quantity:.0f} units."
)

print(
    f"The city with the highest sales is {city_sales.idxmax()} "
    f"with total sales of Rs. {city_sales.max():.2f}."
)

print(
    f"The total sales generated from the dataset is "
    f"Rs. {df['Total_Sales'].sum():.2f}."
)