# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 46
# ============================================================

# now there comes three dimensional arrays .these are the combinations of multiple 2d arrays
import numpy as np
threed = np.array(
    [
        [[1, 8, 4, 6, 3], [0, 5, 3, 2, 6], [7, 5, 0, 4, 3]],
        [
            [5, 3, 6, 3, 6],  # this is an example of 3d array
            [0, 3, 6, 3, 9],
            [2, 0, 7, 0, 6],
        ],
        [[9, 0, 7, 5, 5], [4, 7, 3, 6, 1], [7, 3, 9, 4, 2]],
    ]
)

print(threed)
print(threed.shape)
print(threed[2, 1, 4])  # this is how you can perform indexing in 3d array
threed[:, :, 0] = 44  # saaere dabbe , saari rows and phle column ko 44 kro
print(threed)
print(threed.mean())
print(threed.max())
