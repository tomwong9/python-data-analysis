import pandas as pd
df = pd.read_csv("sales.csv")
print(df.pivot_table(index="region", columns="product", values="amount", aggfunc="sum"))
