# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 28
# ============================================================

import numpy as np

#Operations on numpy array
#Reshaping 
#Indexing
#Fancy and Boolean Indexing 
#Slicing


re_array = np.array([[1,2] , [4,5,] , [7,8,]]) 
print(re_array , re_array.shape)

reshaped = re_array.reshape(2,3)
print(reshaped , reshaped.shape)
#This is called reshaping   

#this is how you flatten your array
flattened = reshaped.flatten()
print(flattened , flattened.shape)

#Indexing 
print(flattened[4])   # this is called indexing in 1d array
print(re_array[2][1])   #indexing in 2d array
print(re_array[1, 1])    #this is also indexing and preferred also 
idx = [0 , 1 , 4]
print(flattened[idx])    #this is called fancy indexing 
print(flattened[flattened > 3])     #this is called boolean indexing
print(flattened[flattened % 2 == 0])   #gives all even numbers indexes


print(flattened[0:3])    #this is called slicing  #start , end , step
