"""
SELF-ASSESSMENT

1. A boolean filter selects only rows that meet a certain condition. For example,
   df[df['region'] == 'South'] returns only rows where the region is South.

2. df["revenue"] returns a Series (one column).
   df[["revenue"]] returns a DataFrame (still one column, but in DataFrame form).
   The difference matters when a method requires a DataFrame instead of a Series.

3. Pandas is useful because it can quickly analyze and manipulate thousands of rows
   of data with just a few lines of code, which is much faster than doing the same
   work manually in Excel.
"""


# ---Exercise 1---

import pandas as pd

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# ---Exercise 2---

south = df[df['region'] == 'South']

print(len(south))
print(south.head())

# ---Exercise 3---

print(df.sort_values('revenue', ascending=False).head(5))

# ---Exercise 4---

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())

# ---Exercise 5---

df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())

print(df['per_unit'].mean())

# ---Exercise 6---

print(df['region'].unique())
print(df['region'].value_counts())

# ---Exercise 7---

selected_df = df[['region', 'product', 'revenue']]

print(selected_df.shape)

# ---Exercise 8---

df.to_csv('data/explored.csv', index=False)

print("File saved successfully")