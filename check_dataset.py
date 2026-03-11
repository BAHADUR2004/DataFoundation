import pandas as pd

# Replace with your file name

df = pd.read_csv(r"C:\Users\Chandu\Downloads\15 Years Stock Data of NVDA AAPL MSFT GOOGL and AMZN.csv")


companies = set()

for col in df.columns:
    if "_" in col:
        company = col.split("_")[1]
        companies.add(company)

print("Companies in dataset:")
print(sorted(companies))