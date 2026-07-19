# perform fast mathematical operations without using loops 
# operators  +-*/ ** // %

import numpy as np
arr = np.array([10,20,30])

print(arr + 5)
print(arr * 8)
print(arr ** 2)


#Aggregation functions
# use summary within data 



arr = np.array([10, 20, 30, 40, 50])

print("Array:", arr)
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Max:", np.max(arr))
print("Min:", np.min(arr))
print("Standard Deviation:", np.std(arr))
print("Variance:", np.var(arr))
print("Cumulative Sum:", np.cumsum(arr))




arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print("Array:\n", arr)

# Total of all elements
print("Total Sum:", np.sum(arr))

# Sum row-wise
print("Row-wise Sum:", np.sum(arr, axis=1))

# Sum column-wise
print("Column-wise Sum:", np.sum(arr, axis=0))

# Mean row-wise
print("Row-wise Mean:", np.mean(arr, axis=1))

# Max column-wise
print("Column-wise Max:", np.max(arr, axis=0))

