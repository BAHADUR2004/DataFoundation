# Load Yahoo cleaned dataset
from google.cloud import bigquery
import pandas as pd
client = bigquery.Client()
yahoo_df = pd.read_csv("data/yahoo_cleaned.csv")

# Convert Date properly
yahoo_df["Date"] = pd.to_datetime(yahoo_df["Date"]).dt.date

# Select only required columns (VERY IMPORTANT)
yahoo_df = yahoo_df[[
    "Date",
    "Company",
    "Close",
    "Volume",
    "Daily_Return",
    "MA_7",
    "MA_30"
]]

yahoo_table = "traineeproject-487705.financial_reporting.fact_yahoo_stock"

client.load_table_from_dataframe(yahoo_df, yahoo_table).result()
print("Yahoo data loaded!")