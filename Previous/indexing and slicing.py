# array[index]   #1d array
# array[row,column]  #2d array


import numpy as np
arr = np.array([10,20,30,40,50])

print(arr[0])
print(arr[2])
print(arr[-1]) #negative ind. start r to l


# slicing 
# syntax---->  array[start:stop:step]
# array[start:stop] 
# negative step, -1 reverse 

arr = np.array([10,20,30,40,50,60])
print(arr[1:5])
print(arr[:5])
print(arr[-1])
print(arr[: : 2])
print(arr[: : -1])

# fancing indexing
# selecting multiple elements at once
print(arr[[0,2,4]])  #this is called fancing indexing


# Boolean masking or filtering
print(arr[arr>25])
