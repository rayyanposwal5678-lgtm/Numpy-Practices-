# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 47
# ============================================================

import numpy as np

array_3dd = np.array([ 
                        [[1,2,3] ,
                        [4,5,6]] ,
                       [[7,8,9], 
                        [1,2,3]],
                        [[2,2,2] , 
                         [4,4,4]]
                        ])

print(array_3dd)
print(array_3dd.ndim)
print(array_3dd.shape)
array_3dd[2 ,: , 2] = 88
print(array_3dd)


print(array_3dd.mean())
print(array_3dd.sum())
print(array_3dd.max())
print(array_3dd.min())
