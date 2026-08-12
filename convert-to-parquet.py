import pandas as pd

df = pd.read_csv("result.md", sep="|")

print(df.dtypes)
print(df.size)