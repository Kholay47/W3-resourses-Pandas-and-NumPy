## 11. Calculate the correlation matrix for a Pandas DataFrame.

import pandas as pd

data = {'Age': [25, 30, 22, 35, 28],
        'Salary': [50000, 60000, 45000, 70000, 55000],
        'Experience': [2, 5, 1, 8, 4]}

df = pd.DataFrame(data)
print(df)

correlation_matrix = df.corr()
print(correlation_matrix)