## 34. Extract the date and time components from a DateTime column.

import pandas as pd

data = {
    "DateTime": ["2012-01-01 08:30:00", "2012-01-02 12:45:00", "2012-01-03 18:15:00"]
}

df = pd.DataFrame(data)

df["DateTime"] = pd.to_datetime(df["DateTime"])

df["Date"] = df["DateTime"].dt.date
df["Time"] = df["DateTime"].dt.time

print(df)
