# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 59
# ============================================================

import numpy as np

# Create a 2D NumPy array
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("Original Array:")
print(arr)

print("\n---------- Aggregation Functions ----------")

# Sum
print("Sum of all elements:", arr.sum())

# Mean
print("Mean (Average):", arr.mean())

# Maximum
print("Maximum value:", arr.max())

# Minimum
print("Minimum value:", arr.min())

# Product
print("Product of all elements:", arr.prod())

# Standard Deviation
print("Standard Deviation:", arr.std())

# Variance
print("Variance:", arr.var())

# Total number of elements
print("Total number of elements:", arr.size)

# Index of maximum element (flattened array)
print("Index of Maximum Value:", arr.argmax())

# Index of minimum element (flattened array)
print("Index of Minimum Value:", arr.argmin())

print("\n---------- Axis-wise Aggregation ----------")

# Sum
print("Column-wise Sum (axis=0):", arr.sum(axis=0))
print("Row-wise Sum (axis=1):", arr.sum(axis=1))

# Mean
print("Column-wise Mean (axis=0):", arr.mean(axis=0))
print("Row-wise Mean (axis=1):", arr.mean(axis=1))

# Maximum
print("Column-wise Maximum (axis=0):", arr.max(axis=0))
print("Row-wise Maximum (axis=1):", arr.max(axis=1))

# Minimum
print("Column-wise Minimum (axis=0):", arr.min(axis=0))
print("Row-wise Minimum (axis=1):", arr.min(axis=1))

# Standard Deviation
print("Column-wise Standard Deviation (axis=0):", arr.std(axis=0))
print("Row-wise Standard Deviation (axis=1):", arr.std(axis=1))

# Variance
print("Column-wise Variance (axis=0):", arr.var(axis=0))
print("Row-wise Variance (axis=1):", arr.var(axis=1))
