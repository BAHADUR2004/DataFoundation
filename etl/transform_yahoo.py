import pandas as pd

df = pd.read_csv("data/yahoo_raw.csv")

# Standardize Date
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

df = df[df["Date"].notna()]

# Remove duplicates
df.drop_duplicates(subset=["Date", "Company"], inplace=True)

# Remove invalid values
df = df[(df["Close"] > 0) & (df["Volume"] > 0)]

# Correct data types
df["Close"] = df["Close"].astype(float)
df["Volume"] = df["Volume"].astype(int)

# Sort data
df.sort_values(["Company", "Date"], inplace=True)

# Calculate KPIs
df["Daily_Return"] = df.groupby("Company")["Close"].pct_change()

df["MA_7"] = df.groupby("Company")["Close"].rolling(7).mean().reset_index(0, drop=True)
df["MA_30"] = df.groupby("Company")["Close"].rolling(30).mean().reset_index(0, drop=True)

# Remove abnormal extreme returns
df = df[df["Daily_Return"].abs() < 0.5]

# Remove null rows
df.dropna(inplace=True)

# Save cleaned dataset
df.to_csv("data/yahoo_cleaned.csv", index=False)

print("Yahoo dataset cleaned successfully!")
print(df.head())