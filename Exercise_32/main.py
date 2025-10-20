## 32. Merge two DataFrames based on multiple columns.

import pandas as pd

data1 = {
    "ID": [1, 2, 3, 4],
    "Name": ["Imen", "Karthika", "Cosimo", "Cathrine"],
    "Department": ["HR", "IT", "Finance", "IT"],
}

data2 = {
    "ID": [1, 2, 3, 5],
    "Salary": [50000, 60000, 45000, 70000],
    "Department": ["HR", "IT", "Finance", "Marketing"],
}

df_1 = pd.DataFrame(data1)
df_2 = pd.DataFrame(data2)

merged_df = pd.merge(df_1, df_2, on=["ID", "Department"], how="inner")

print(merged_df)
