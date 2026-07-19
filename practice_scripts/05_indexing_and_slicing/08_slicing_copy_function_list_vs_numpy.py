# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 35
# ============================================================

import numpy as np

# Copy vs View       #slicing in python list vs numpy arrays
nums = [1, 2, 3, 4, 5]
sub_list = nums[1:4]
print(sub_list)
sub_list[1] = 200
             #this is the method python slicing numpy slicing is also the same 
print(sub_list)
print(nums)

arr = np.array([1, 2, 3, 4, 5])
sub_arr = arr[1:3].copy()   # we can manullay create copy in this

print(sub_arr)

sub_arr[0] = 200

print(sub_arr)
print(arr)                #copy function means that sub_arr is now independent array
                        #both have new seperate memory addresses
                        #copy function creates a new seperate array
