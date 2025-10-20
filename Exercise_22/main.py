# 22. Reshape a 1D NumPy array into a 2D array.

import numpy as np

array_1 = np.array([1,2,3,4,5,6,7,8,9])

array_2 = np.reshape(array_1, (3,3))
print(array_2)