from google.cloud import bigquery
import pandas as pd
import os

# -------------------------------
# Configuration
# -------------------------------

PROJECT_ID = "traineeproject-487705"
DATASET_ID = "financial_reporting"

YAHOO_TABLE = f"{PROJECT_ID}.{DATASET_ID}.fact_yahoo_raw"
KAGGLE_TABLE = f"{PROJECT_ID}.{DATASET_ID}.fact_kaggle_stock"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

YAHOO_FILE = os.path.join(BASE_DIR, "data", "yahoo_cleaned.csv")
KAGGLE_FILE = os.path.join(BASE_DIR, "data", "kaggle_cleaned.csv")

# -------------------------------
# BigQuery Client
# -------------------------------

client = bigquery.Client()

# -------------------------------
# Load Yahoo  Dataset
# -------------------------------

print("Loading Yahoo  Dataset...")

yahoo_df = pd.read_csv(YAHOO_FILE)

# Ensure Date column is proper datetime
yahoo_df["Date"] = pd.to_datetime(yahoo_df["Date"])

job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_TRUNCATE"  # Overwrite existing data
)

yahoo_job = client.load_table_from_dataframe(
    yahoo_df,
    YAHOO_TABLE,
    job_config=job_config
)

yahoo_job.result()

print("✅ Yahoo data loaded successfully!")

# -------------------------------
# Load Kaggle Cleaned Dataset
# -------------------------------

print("Loading Kaggle Cleaned Dataset...")

kaggle_df = pd.read_csv(KAGGLE_FILE)

# Ensure Date column is proper datetime
kaggle_df["Date"] = pd.to_datetime(kaggle_df["Date"])

kaggle_job = client.load_table_from_dataframe(
    kaggle_df,
    KAGGLE_TABLE,
    job_config=job_config
)

kaggle_job.result()

print("✅ Kaggle data loaded successfully!")

print("🚀 All datasets loaded successfully!")