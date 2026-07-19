# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 33
# ============================================================

import numpy as np

#slicing diff between python list and numpy array 
list = [ 23, 45 ,56 ,67 ,78 , 89 ]
sub_list = list[1:4]
sub_list[2] = 666
print(sub_list)
print(list)      #python creates a copy
 

n_arr2 = np.array(list)
sub_array = n_arr2[1:4]      #NumPy slicing returns a view, not a copy.
#sub_array = n_arr2[1:4].copy()  #if we want copy so we have to use this function
sub_array[2] = 333
print(sub_array)
print(n_arr2)
