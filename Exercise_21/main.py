## 21. Find the index of the maximum and minimum value in a NumPy array.

import numpy as np

array_1 = np.array([1,20,30,40,100])

min_value = np.argmin(array_1)
max_value = np.argmax(array_1)

print(min_value)
print(max_value)