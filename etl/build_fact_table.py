import pandas as pd



# Load cleaned datasets

kaggle = pd.read_csv("data/kaggle_cleaned.csv")

yahoo = pd.read_csv("data/yahoo_cleaned.csv")



# Convert Date properly

kaggle["Date"] = pd.to_datetime(kaggle["Date"]).dt.date

yahoo["Date"] = pd.to_datetime(yahoo["Date"]).dt.date



# Map company names to surrogate keys

company_map = {

    "AAPL": 1,

    "AMZN": 2,

    "GOOGL": 3,

    "MSFT": 4,

    "NVDA": 5

}



kaggle["company_key"] = kaggle["Company"].map(company_map)

yahoo["company_key"] = yahoo["Company"].map(company_map)



# Select only fact columns (NO source_key)

kaggle_fact = kaggle[[

    "Date", "company_key",

    "Close", "Volume", "Daily_Return", "MA_7", "MA_30"

]]



yahoo_fact = yahoo[[

    "Date", "company_key",

    "Close", "Volume", "Daily_Return", "MA_7", "MA_30"

]]



# Merge both datasets vertically

fact_df = pd.concat([kaggle_fact, yahoo_fact], ignore_index=True)



# Save unified fact table

fact_df.to_csv("data/fact_stock_data.csv", index=False)



print("Fully merged fact table created!")

print("Total rows:", len(fact_df))