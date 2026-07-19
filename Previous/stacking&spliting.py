# stacking--> combining mutliple arrays ver or horizontly
# vstack()
# hstack()

import numpy as np


arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
print(np.vstack((arr1,arr2)))
print(np.hstack((arr1,arr2)))

# splitting
# np.split
# np.hsplit
# np.vsplit
arrr = np.array([10,20,30,40,50,60,70,80])
print(np.split(arrr,4))
#print(np.vsplit(arrr,4))works only with 2d or mor array
print(np.hsplit(arrr,4))
