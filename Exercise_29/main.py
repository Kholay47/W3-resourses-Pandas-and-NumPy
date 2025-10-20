## 29. Apply a custom function to each element in a Pandas DataFrame.

import pandas as pd

data = {
    "Name": ["Imen", "Karthika", "Cosimo", "Cathrine"],
    "Age": [25, 30, 22, 35],
    "Salary": [50000, 60000, 45000, 70000],
}

df = pd.DataFrame(data)


def add_bonus(salary):
    return salary + 15000


df["Bonus"] = df["Salary"].apply(add_bonus)

print(df)
