import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder if not exists
os.makedirs("output", exist_ok=True)

# Load dataset
df = pd.read_csv(r"data\OnlineRetail DataSet.csv")

print("Dataset Loaded Successfully!")
print(df.head())

# Dataset Shape
print(f"\nRows: {df.shape[0]}, Columns: {df.shape[1]}")

# Dataset Info
print("\nDataset Info:")
print(df.info())

# Handle Missing Values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

df["Description"] = df["Description"].fillna("Unknown")
df["CustomerID"] = df["CustomerID"].fillna(0)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Remove Duplicates
print("\nDuplicate Rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicates Removed!")
print("Remaining Duplicates:", df.duplicated().sum())

# Convert Data Types
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors='coerce')

# Remove Invalid Entries
df = df[df["Quantity"] > 0]
df = df[df["UnitPrice"] >= 0]

# Standardize Text
df["Description"] = df["Description"].str.strip().str.title()

# Feature Engineering
df["MonthYear"] = df["InvoiceDate"].dt.to_period("M")
df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

# Save Cleaned Dataset
df.to_csv("output/cleaned_online_retail.csv", index=False)

print("\nCleaned dataset saved successfully!")

# -----------------------------
# DATA ANALYSIS & VISUALIZATION
# -----------------------------

# Top Selling Products
top_products = df["Description"].value_counts().head(10)

plt.figure(figsize=(12,6))
top_products.plot(kind="bar")
plt.title("Top 10 Best Selling Products")
plt.xlabel("Products")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("output/top_products.png")
plt.close()

# Monthly Revenue Trend
monthly_sales = df.groupby("MonthYear")["TotalPrice"].sum()

plt.figure(figsize=(12,6))
monthly_sales.plot(kind="line", marker='o')

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.tight_layout()
plt.savefig("output/monthly_sales.png")
plt.close()

# Country Wise Sales
country_sales = df.groupby("Country")["TotalPrice"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(12,6))
country_sales.plot(kind="bar")

plt.title("Top 10 Countries by Sales")
plt.xlabel("Country")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("output/country_sales.png")
plt.close()

# Correlation Heatmap
plt.figure(figsize=(10,6))

sns.heatmap(
    df[["Quantity", "UnitPrice", "TotalPrice"]].corr(),
    annot=True
)

plt.title("Correlation Heatmap")

plt.tight_layout()
plt.savefig("output/heatmap.png")
plt.close()

print("\nAnalysis Completed Successfully!")
print("Graphs saved in output folder.")

