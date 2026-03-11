import yfinance as yf
import pandas as pd
import os

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

# 🔹 MODIFY YOUR COMPANY LIST HERE
companies = [
    "AAPL",
    "MSFT",
    "GOOGL",
    "AMZN",
    "NVDA"      
]

all_data = []

print("Starting market data download...\n")

for i, company in enumerate(companies, start=1):

    print(f"[{i}/{len(companies)}] Downloading {company}...")

    try:
        df = yf.download(company, period="5y", interval="1d", progress=False)

        if df.empty:
            print(f"⚠ No data found for {company}")
            continue

        # Fix possible multi-index column issue
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        df.reset_index(inplace=True)

        df = df[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']]

        df["Company"] = company

        all_data.append(df)

        print(f"✔ {company} downloaded successfully")

    except Exception as e:
        print(f"❌ Error downloading {company}: {e}")

# Combine all company data
if all_data:
    final_df = pd.concat(all_data, ignore_index=True)

    final_df.to_csv("data/yahoo_raw.csv", index=False)

    print("\n✅ Market data saved successfully!")
    print(final_df.head())

else:
    print("❌ No data downloaded.")