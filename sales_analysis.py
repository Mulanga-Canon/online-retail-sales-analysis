import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_FILE = Path("sales.csv")
OUTPUT_DIR = Path("charts")
OUTPUT_DIR.mkdir(exist_ok=True)

# Load data
df = pd.read_csv(DATA_FILE)

# Clean column names
df.columns = [c.strip() for c in df.columns]

# Basic cleaning
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")
df = df.dropna(subset=["Date", "Product", "Quantity", "UnitPrice"])

# Remove invalid transactions
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Summary
total_revenue = df["Revenue"].sum()
total_units = df["Quantity"].sum()
orders = df["OrderID"].nunique()
avg_order_value = total_revenue / orders

print("ONLINE RETAIL SALES ANALYSIS")
print("-" * 35)
print(f"Total revenue: R{total_revenue:,.2f}")
print(f"Units sold: {total_units:,.0f}")
print(f"Orders: {orders:,}")
print(f"Average order value: R{avg_order_value:,.2f}")

# Monthly revenue
monthly = df.groupby(df["Date"].dt.to_period("M"))["Revenue"].sum()
monthly.index = monthly.index.astype(str)

plt.figure(figsize=(10, 5))
monthly.plot(marker="o")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_revenue.png")
plt.close()

# Top products
top_products = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_products.png")
plt.close()

# Revenue by category
category_revenue = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
category_revenue.plot(kind="bar")
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "category_revenue.png")
plt.close()

# Quantity by category
category_quantity = df.groupby("Category")["Quantity"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
category_quantity.plot(kind="bar")
plt.title("Units Sold by Category")
plt.xlabel("Category")
plt.ylabel("Units Sold")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "category_quantity.png")
plt.close()

print("\nCharts saved to the 'charts' folder.")
