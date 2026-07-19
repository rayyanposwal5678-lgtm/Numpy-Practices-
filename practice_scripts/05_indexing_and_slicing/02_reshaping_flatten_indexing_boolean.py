# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 29
# ============================================================

import numpy as np

# Setup: creating the variable this cell originally depended on
re_array = np.array([[1,2] , [4,5,] , [7,8,]])
reshaped = re_array.reshape(2,3)
flattened = reshaped.flatten()

my_array = np.array([[1,2,1] ,[3,4,3] , [4,5,4] , [5,6,5] , [6,7,6] , [7,8,7]])
# print(my_array)
reshaped_array = my_array.reshape(3,6)  #this is the way of changing shape of array
print(reshaped_array) 

flattened_array = reshaped_array.flatten() #this is way of flattening the array 
print(flattened_array)  
print(flattened_array[6])  #indexing in simple flattened  array 
print(reshaped_array[2 , 4])  #indexing in 2d array
print(reshaped_array[1][2])    #indexing in 2d array upper is the best way 
ind = [0 ,2  , 4 , 5]
print(flattened[ind])    #this is called fancy indexing
print(flattened[0:3])  #this is called slicing in 1d simple array

# now boolean indexing 
print(flattened > 3 )     #this is the boolean indexing that return true or false
print(flattened[flattened > 3 ])  # now it return the values that are greater than 3 
print(flattened[flattened % 2 == 0]) # gives values that can be divided by 2 


