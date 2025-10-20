## 33. Aggregate data in a DataFrame by multiple functions.

import pandas as pd

data = {
    "Department": ["HR", "IT", "Finance", "IT", "HR", "Finance"],
    "Salary": [50000, 60000, 45000, 70000, 55000, 60000],
    "Experience": [2, 5, 1, 7, 3, 4],
}

df = pd.DataFrame(data)

aggregate_df = (
    df.groupby("Department")
    .agg({"Salary": ["mean", "sum"], "Experience": "max"})
    .reset_index()
)

print(aggregate_df)
