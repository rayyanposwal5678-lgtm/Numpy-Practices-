# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 22
# ============================================================

import numpy as np


#there are numpy built in array functions

arr1 = np.zeros((3,3) , dtype= "int") #prefill with zeros
print(arr1 , arr1.shape )
arr2 = np.ones((3,5) , dtype= "int") #prefill with ones
print(arr2 , arr2.shape)
arr3 = np.full((2,2) , 288 , dtype= "int")  #prefill with custom value
print(arr3  , arr3.shape)
arr4 = np.eye((3) , dtype= "int")    #identity matrix
print(arr4  , arr4.shape)
arr5 = np.arange(0 , 11)   #same like range in python 
print(arr5  , arr5.shape)
arr6 = np.linspace(1,100,7 , dtype = "int")
print(arr6 , arr6.shape , arr6.dtype )
