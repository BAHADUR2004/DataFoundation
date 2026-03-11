import pandas as pd

df = pd.read_csv("data/yahoo_raw.csv")

print("Companies in dataset:")
print(df["Company"].unique())