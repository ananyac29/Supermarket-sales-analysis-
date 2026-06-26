import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("/storage/emulated/0/sales.csv")

# Create Total Sales column
df["Total Sales"] = df["Quantity"] * df["Price"]

print("========== SUPERMARKET SALES DATA ==========")
print(df)

print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())

# Bar Graph
plt.figure(figsize=(8,5))
plt.bar(df["Product"], df["Total Sales"])
plt.title("Supermarket Sales Analysis")
plt.xlabel("Products")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Pie Chart
plt.figure(figsize=(6,6))
plt.pie(df["Total Sales"], labels=df["Product"], autopct="%1.1f%%")
plt.title("Sales Distribution")
plt.show()

print("\nSupermarket Sales Analysis Completed Successfully!")