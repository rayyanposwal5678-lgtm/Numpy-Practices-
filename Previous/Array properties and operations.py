# Numpy arrays properties ----> shape size type 

# check array shape working with multidimentional array 
import numpy as np 
array_2d = np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]])      #2d array
print(array_2d.shape)


print(array_2d.size)  #total number of elements in arrays




# ndim()---> check number of dimensions 
print(array_2d.ndim)


array_3d = np.array([[[1,2],[3,4],[5,6],[7.8,8]]])    #3d array

print(array_3d.ndim)

# check data type of elements in array  
# dtype() function
print(array_3d.dtype)