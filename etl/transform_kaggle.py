import pandas as pd

# Load dataset
df = pd.read_csv("data/kaggle_stock.csv")

# Standardize Date
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Remove rows with invalid dates
df = df[df["Date"].notna()]

# Identify Close and Volume columns
close_cols = [col for col in df.columns if col.startswith("Close_")]
volume_cols = [col for col in df.columns if col.startswith("Volume_")]

# Convert wide → long format
df_close = df.melt(
    id_vars=["Date"],
    value_vars=close_cols,
    var_name="Company",
    value_name="Close"
)

df_close["Company"] = df_close["Company"].str.replace("Close_", "")

df_volume = df.melt(
    id_vars=["Date"],
    value_vars=volume_cols,
    var_name="Company",
    value_name="Volume"
)

df_volume["Company"] = df_volume["Company"].str.replace("Volume_", "")

final_df = pd.merge(df_close, df_volume, on=["Date", "Company"])

# Remove duplicates
final_df.drop_duplicates(subset=["Date", "Company"], inplace=True)

# Remove invalid prices and volumes
final_df = final_df[(final_df["Close"] > 0) & (final_df["Volume"] > 0)]

# Ensure correct data types
final_df["Close"] = final_df["Close"].astype(float)
final_df["Volume"] = final_df["Volume"].astype(int)

# Sort properly
final_df.sort_values(["Company", "Date"], inplace=True)

# Calculate KPIs
final_df["Daily_Return"] = final_df.groupby("Company")["Close"].pct_change()

final_df["MA_7"] = final_df.groupby("Company")["Close"].rolling(7).mean().reset_index(0, drop=True)
final_df["MA_30"] = final_df.groupby("Company")["Close"].rolling(30).mean().reset_index(0, drop=True)

# Remove abnormal extreme returns (> 50% movement)
final_df = final_df[final_df["Daily_Return"].abs() < 0.5]

# Remove null rows from rolling
final_df.dropna(inplace=True)

# Save cleaned dataset
final_df.to_csv("data/kaggle_cleaned.csv", index=False)

print("Kaggle dataset cleaned successfully!")
print(final_df.head())