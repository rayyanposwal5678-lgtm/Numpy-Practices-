# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 23
# ============================================================

import numpy as np

#there are some built in numpy array functions 
array1 = np.zeros((3,4))
print(array1)
array2 = np.ones((2,2))  #prints an array filled with ones and you have to define its shape
print(array2)
array3 = np.full((3,3) , 88)   #fill array with a custom value
print(array3)  
array4 = np.eye(3)   #this creates an identity matrix
print(array4)
array5 = np.arange(1,8,2)   #works same as python range function
print(array5)
array6 = np.linspace(1,70 , 4 , dtype= int)  #to divide the array into pieces eg 4 
print(array6)
print(array6.shape , array6.dtype , array6.ndim)
