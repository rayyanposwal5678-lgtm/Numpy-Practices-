# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 19
# ============================================================

import numpy as np 
mat = np.array([[1,2,3] , [4,4,4] , [3,4,5]])
print(mat)
print(type(mat))
print(mat.shape)  #no of rows and columns
print(mat.ndim)
print(mat.size)
print(mat.dtype)
print(mat.shape[0])  #no of rows
print(mat.shape[1])  #no of columns
print(mat[0])   #first row complete
print(mat[1])   #second row complete
print(mat[:,0])  #first column
print(mat[:,2])  #now we accessed third column 
print(mat[1,2])   #we accessed element at second row and third column..which is 4
