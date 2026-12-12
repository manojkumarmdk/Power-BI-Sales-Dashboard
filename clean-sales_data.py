# Power BI Sales Dashboard - Data Cleaning
# Like cleaning a bank passbook - remove duplicate entries, fill missing names, fix dates

import pandas as pd

# 1. Read messy file
df = pd.read_csv("sales_data_raw.csv")
print("Raw rows:", len(df))

# 2. Remove duplicate rows - same Order ID twice
df = df.drop_duplicates()

# 3. Fill missing Customer name
df["Customer"] = df["Customer"].fillna("Unknown").replace("", "Unknown")

# 4. Fix Sales - make it number, fill missing with average
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Sales"] = df["Sales"].fillna(df["Sales"].median())

# 5. Fix Date - make it real date
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d-%m-%Y", errors="coerce")

# 6. Add Month column for trend chart
df["Month"] = df["Order Date"].dt.strftime("%b %Y")

# 7. Save clean file for Power BI
df.to_csv("sales_data_cleaned.csv", index=False)
print("Clean rows:", len(df))
print(df.head())
print("Done - now open sales_data_cleaned.csv in Power BI")
