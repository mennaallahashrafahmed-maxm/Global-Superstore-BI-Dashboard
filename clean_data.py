import pandas as pd
from pathlib import Path

# Read the original dataset
data_path = Path("data") / "Global_Superstore2.csv"

df = pd.read_csv(data_path, encoding="cp1252")

# Check the original data
print("Dataset Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

# Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%d-%m-%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="%d-%m-%Y"
)

# Remove duplicate rows
df = df.drop_duplicates()

# Create new analytical columns
df["Year"] = df["Order Date"].dt.year

df["Month Number"] = df["Order Date"].dt.month

df["Month-Year"] = (
    df["Order Date"].dt.to_period("M").astype(str)
)

df["Days to Ship"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

df["Profit Margin %"] = (
    df["Profit"] / df["Sales"].where(df["Sales"] != 0)
) * 100

# Save cleaned dataset
output_path = Path("data") / "global_superstore_cleaned.csv"

df.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\nCleaning Completed!")
print("Final Shape:", df.shape)
print("Cleaned dataset saved successfully.")