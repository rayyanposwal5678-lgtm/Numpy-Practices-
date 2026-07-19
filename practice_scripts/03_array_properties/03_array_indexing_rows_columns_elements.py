# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 20
# ============================================================

import numpy as np

rayyan = np.array([[1,2,3,4,5,6,7] , [4,5,6,7,8,9,0] , [9,8,7,6,88,4,3]])
print(rayyan.shape)
print(type(rayyan))
print(rayyan.shape[0])   #prints the numbers of rows 
print(rayyan.shape[1])        #prints the numbers of columns
print(rayyan[2])        #prints the row itself
print(rayyan[:,6])  #prints the last column
print(rayyan[2,4])    #prints the selected element
print(rayyan[1,:])  #prints the second row

#this is all about indexing in numpy arrays
