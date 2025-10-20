## 35. Resample time-series data in a DataFrame.

import pandas as pd

index = pd.date_range("1/1/2025", freq="min", periods=20)
series = pd.Series(range(20), index=index)

print(series)

series = series.resample("2min").mean()

print("resampled series:\n ", series)
