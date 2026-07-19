# change type of datatype .astype
# convert text to number for example 

# syntax = array.astype(newtype)

import numpy as np
arr = np.array([1.2,2.4,3.6])
print(arr.dtype)

int_arr = arr.astype(int)
print(int_arr)
print(int_arr.dtype)    #array converts float into integer

