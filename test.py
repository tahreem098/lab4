import pandas as pd
df = pd.read_csv("sales.csv")
print(df.shape)
print(df["product"].nunique())
print(df.describe().loc[["mean","max"]].round(1))