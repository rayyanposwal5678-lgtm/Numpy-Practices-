# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 43
# ============================================================

#Multi-dimensional arrays
import numpy as np
arr2D = np.array([[1,2,3] , [4,5,6] , [7,8,9]])
print(arr2D , arr2D.ndim)

sum_of_array = np.sum(arr2D)
print(sum_of_array)

sum_of_rows = np.sum(arr2D , axis = 0)   #it means sum of rows
print(sum_of_rows)
sum_of_cols = np.sum(arr2D , axis = 1)   #it means sum of cols
print(sum_of_cols)
                    #Think of Axis 0 as going down the rows (vertically).
print(arr2D[1:2 , 2:3])     #this is slicing in 2d array

# Notice the double brackets.
# Why?
# Because slicing always returns a NumPy array, even if it contains just one element.
