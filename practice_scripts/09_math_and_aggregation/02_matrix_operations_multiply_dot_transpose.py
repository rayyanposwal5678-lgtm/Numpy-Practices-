# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 49
# ============================================================

import numpy as np

#Matrix operations
a = np.array([[1,2,3] , 
            [4,5,6] , 
            [7,8,9]])
b = np.array([[4,3,6] , 
                [2,8,1] , 
                [7,5,9]])
print(a + b)
print(a*b)    #element to element multiplication
print(a@b)    #matrix multiplicaion
print(np.dot(a,b))   #it is the same as @ ...matrix multiplication
print(a.T)   #transpose of A
