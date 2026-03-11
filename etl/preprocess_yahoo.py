import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

input_file = os.path.join(BASE_DIR, "data", "yahoo_raw.csv")
output_file = os.path.join(BASE_DIR, "data", "yahoo_cleaned.csv")

df = pd.read_csv(input_file)

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Remove duplicates
df = df.drop_duplicates()

# Drop missing values
df = df.dropna()

# Ensure proper sorting
df = df.sort_values(["Company", "Date"])

df.to_csv(output_file, index=False)

print("Yahoo preprocessing completed successfully!")