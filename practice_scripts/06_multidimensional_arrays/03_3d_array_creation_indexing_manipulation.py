# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 45
# ============================================================

#3D-arrays
import numpy as np

arr3D = np.array([
    [
        [1,2,3],
        [4,5,6]
    ],

    [
        [7,8,9],
        [10,11,12]
    ]
])

print(arr3D)

print(arr3D.shape)

print(arr3D[0,1,2])

print(arr3D[:, :, 1])

arr3D[ : , : , :] = 88   # we can also manipulate
print(arr3D)
