# reshaping---> change dimentions of arrays without modifying the data
# dimentions are the no of rows and column in array
# convert 1d to 2d or 2d to 3d
# arr.reshape() function 
# no of elements remains same 
#reshape does not return copy but view
# reshape(rows, columns) specify new shape
# only if dimentions match 

import numpy as np
arr = np.array([1,2,3,4,5,6])
reshaped_arr = arr.reshape(3,2)
print(reshaped_arr)


# flattening array
# 1 ravel  2 flatten
# used to convert multi dim array to 1d array
# .ravel()-->view    it affects array
# .flatten--->copy  no modifications

arr2 = np.array([[1,2,3],[4,5,6]])
print(arr2.ravel())
print(arr2.flatten())

# insert in array index 
# np.insert(array,index,value,axis= none )
# # axis = none if it is flattened array 
# axis = 0  row-wise     if 1 column wise 

arr = np.array([10,20,30,50,60])
print(arr)
new_arr = np.insert(arr,3,40,axis = 0)
print(new_arr)

# insert in 2d array
arr2d = np.array([[1,2],[5,6],[7,8]])
print(arr2d)
# insert a new rox at index 1
new_arr2d = np.insert(arr2d ,1, [3,4], axis = 0)
print(new_arr2d)

# append ---> add element at the end 
new_appended_arr = np.append(new_arr,[70,80,90])
print(new_appended_arr)

# concatinate ---> merge or join two arrays 
#np.concatenate((array1,array2),axis=0)
# axis 0 = vertical stacking
# axis 1 = horizontal stacking

import numpy as np
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])

new_arr = np.concatenate((arr1,arr2))
print(new_arr)




#removing elements from array 
# delete function  np.delete(array,index,axis= 0)

deleted_fun = np.delete(new_arr,3)
print(deleted_fun)

# in 2d array 
array_2d = np.array([[1,2,3],[4,5,6]])
new_array_2d = np.delete(array_2d,0, axis = 1)
print(new_array_2d)