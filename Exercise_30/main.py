## 30. Rename columns in a Pandas DataFrame.

import pandas as pd

data = {'A':(1,2,3), 'B':(4,5,6), 'D':(7,8,9)}

df= pd.DataFrame(data)
print("Before renaming:\n", df)

renamed_df = df.rename(columns={'D':'C'})
print("After renaming:\n",renamed_df)