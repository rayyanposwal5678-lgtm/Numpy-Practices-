# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 25
# ============================================================

import numpy as np

#properties of array 
array = np.array([[1,2,3] , [4,5,6] , [7,8,9]])
print(array)
print(array.shape)
print(array.size)
print(array.dtype)
print(array.ndim)


array_new = array.astype(str)
print(array_new , array_new.dtype)     #in python we call it type casting to change in dtype of any array 
