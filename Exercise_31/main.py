## 31. Create a new DataFrame by transposing an existing one.

import pandas as pd

data = {
    "Name": ["Imen", "Karthika", "Cosimo", "Cathrine"],
    "Age": [25, 30, 22, 35],
    "Salary": [50000, 60000, 45000, 70000],
}

df = pd.DataFrame(data)

print("Before Transpose: \n", df)
transposed_df = df.T

print("After transpose:\n", transposed_df)
