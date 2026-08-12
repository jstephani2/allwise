import pandas as pd

try:
    pd.set_option('display.max_rows', None) # Display all rows
    result = pd.read_parquet('./wise-allwise-parquet/wise-allwise.parquet', engine='pyarrow')
except Exception as e:
    print(e)
print(result.dtypes)
print(result.size)
print(result.head(10)["tmass_key"])