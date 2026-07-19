# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 18
# ============================================================

import numpy as np

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Matrix:")
print(matrix)

print("\nShape:", matrix.shape)

print("\nRows:", matrix.shape[0])
print("Columns:", matrix.shape[1])

print("\nFirst Row:")
print(matrix[0])

print("\nSecond Column:")
print(matrix[ :,1])

print("\nElement at Row 2 Column 3:")
print(matrix[1, 2])
