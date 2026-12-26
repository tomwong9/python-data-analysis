import pandas as pd
df = pd.read_csv("data.csv")
print(df.corr(numeric_only=True))
