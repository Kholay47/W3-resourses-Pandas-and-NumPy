## 28. Sort a Pandas DataFrame by values in a specific column.

import pandas as pd

data = {'Name': ['Imen', 'Karthika', 'Cosimo', 'Cathrine'],
        'Age': [25, 30, 22, 35],
        'Salary': [50000, 60000, 45000, 70000]}

df = pd.DataFrame(data)

Sorted_df = df.sort_values(by='Salary', ascending=False)

print(Sorted_df)