## 36. Perform a rolling calculation on a numerical column in a DataFrame.

import pandas as pd

data = {"Value": [10, 15, 20, 25, 30, 35, 40, 45, 50]}

df = pd.DataFrame(data)

rolling_sum = df["Value"].rolling(window=2).sum()

df["Rolling_sum"] = rolling_sum

print(df)
