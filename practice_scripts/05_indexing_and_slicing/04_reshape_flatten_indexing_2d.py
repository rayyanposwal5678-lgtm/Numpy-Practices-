# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 31
# ============================================================

import numpy as np

box  = np.array([[1,3,4,5] , [7,6,5,4]])
print(box)
print(box[1][2])   #this is called indexing in 2d array
re_shaped = box.reshape(4,2)
print(re_shaped)
f = re_shaped.flatten()   #this is how you flatten your array
print(f)

print(f[3]) #this is called indexing in 1d array
