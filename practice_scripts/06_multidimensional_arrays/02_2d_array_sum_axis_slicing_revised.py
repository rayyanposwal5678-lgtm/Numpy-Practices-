# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 44
# ============================================================

import numpy as np 
ar2d = np.array([[23,34,45,56,67], [51,34,57,26,72] , [81,72,87,26,98]])
print(ar2d)
print(ar2d.sum())  #this is how you can find sum of elements
sum_of_rows = np.sum(ar2d , axis= 0)#this find sum of rows but common sense start from colmn
print(sum_of_rows)
sum_of_col = np.sum(ar2d , axis= 1) #this find sum of col but common sense ..start from row
print(sum_of_col)

print(ar2d[0:2 , 1:3])  #this is called slicing in 2d array 
print(ar2d[1,3])  #this is called indexing 
