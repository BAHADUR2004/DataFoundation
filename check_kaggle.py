import pandas as pd

df = pd.read_csv("data/kaggle_stock.csv")
print(df["Date"].min())
print(df["Date"].max())