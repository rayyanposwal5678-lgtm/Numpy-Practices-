import numpy as np

# example1

# Python list
list1 = [1, 2, 3, 4, 5]

# NumPy array
array1 = np.array([1, 2, 3, 4, 5])

# Mathematical operation
print("List multiplication:", list1 * 2)       # Repeats the list twice
print("Array multiplication:", array1 * 2)     # Multiplies each element by 2

# Explanation:
# In lists, *2 means repeating the list
# In arrays, *2 performs element-wise multiplication










# example2

import numpy as np

# 1D Array
a = np.array([10, 20, 30])
print("1D Array:\n", a)

# 2D Array
b = np.array([[1, 2, 3], [4, 5, 6]])
print("\n2D Array:\n", b)

# 3D Array
c = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[7, 8, 9], [10, 11, 12]]
])
print("\n3D Array:\n", c)



# example3 

import numpy as np

arr = np.array([[10, 20, 30], [40, 50, 60]])

print("Array:\n", arr)
print("Shape:", arr.shape)   # shape → (rows, columns)
print("Size:", arr.size)     # size → total number of elements
print("Dimensions:", arr.ndim)  # ndim → number of dimensions
print("Data Type:", arr.dtype)  # dtype → type of array elements



#example4

import numpy as np

# Create a 1D array from 1 to 12
arr = np.arange(1, 13)  # arange(start, stop) → creates sequence from start to stop-1
print("Original array:", arr)

# Reshape it into 3x4
reshaped = arr.reshape(3, 4)  # reshape() → changes array shape without changing data
print("\nReshaped array (3x4):\n", reshaped)

# Change datatype to float
float_arr = reshaped.astype(float)  # astype() → converts datatype
print("\nArray after changing datatype to float:\n", float_arr)


# example5 

import numpy as np

# Create a 4x4 identity matrix
I = np.eye(4)   # eye(n) → creates n×n identity matrix
print("Identity Matrix:\n", I)

# Multiply with scalar value
print("\n5 × Identity Matrix:\n", I * 5)
#Add with scalar value
print(I+45)


# example6
import numpy as np

arr = np.array([[10, 20, 30], [40, 50, 60]])

print("Array:\n", arr)
print("Sum:", arr.sum())          # sum() → total of all elements
print("Mean:", arr.mean())        # mean() → average of all elements
print("Max:", arr.max())          # max() → largest element
print("Min:", arr.min())          # min() → smallest element
print("Standard Deviation:", arr.std())  # std() → spread of data
print("Variance:", arr.var())     # var() → average of squared deviation


#example7

import numpy as np

arr = np.array([[5, 10, 15],
                [20, 25, 30],
                [35, 40, 45]])

print("Array:\n", arr)
print("\nSum along rows (axis=1):", arr.sum(axis=1))  # axis=1 → across columns
print("Mean along columns (axis=0):", arr.mean(axis=0))  # axis=0 → down the rows


#example8

import numpy as np

a = np.array([10, 20, 30, 40])
b = np.array([1, 2, 3, 4])

print("a + b =", a + b)     # Addition
print("a - b =", a - b)     # Subtraction
print("a * b =", a * b)     # Multiplication
print("a / b =", a / b)     # Division
print("a // b =", a // b)   # Floor division → removes decimal part
print("a % b =", a % b)     # Modulus → remainder
print("a ** b =", a ** b)   # Power operation → a raised to b


# example9

import numpy as np

marks = np.array([
    [85, 90, 78],
    [70, 88, 92],
    [60, 75, 80],
    [95, 85, 98]
])

print("Student Marks:\n", marks)

# Average marks of each student
student_avg = marks.mean(axis=1)  # axis=1 → row-wise mean
print("\nAverage marks of each student:", student_avg)

# Average marks in each subject
subject_avg = marks.mean(axis=0)  # axis=0 → column-wise mean
print("Average marks in each subject:", subject_avg)

# Overall average
print("Overall class average:", marks.mean())

# Highest and lowest marks
print("Highest marks:", marks.max())
print("Lowest marks:", marks.min())

# Convert to float
marks_float = marks.astype(float)  # astype() → changes data type
print("\nMarks (float type):\n", marks_float)



# example10

import numpy as np

# 3x3 array
matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# Broadcast scalar to every element
print("Matrix + 10:\n", matrix + 10)  # Broadcasting adds 10 to every element

# Broadcasting with another array
row = np.array([1, 2, 3])
print("\nMatrix + Row Array:\n", matrix + row)
# Each row of 'matrix' adds [1,2,3] respectively → broadcasting
