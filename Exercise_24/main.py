## 24. Concatenate two NumPy arrays vertically.

import numpy as np

array_1 = np.array([1,2,3])
array_2 = np.array([4,5,6])

array_3 = np.vstack((array_1, array_2))
print(array_3)