## 12. Calculate the cumulative sum of a NumPy array and store the results in a new Pandas DataFrame column.

import numpy as np
import pandas as pd

data = {'Values': [100, 200, 300, 400, 500]}

df = np.array(data['Values'])
print(df)

cumulative_sum = np.cumsum(df)
print(cumulative_sum)

new_df = pd.DataFrame(df, cumulative_sum)

print(new_df)