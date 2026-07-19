# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 37
# ============================================================

#complex numbers in numpy 
import numpy as np
complexx = np.array([3 + 6j])
print(complexx)
print(complexx.real)   #to print real part 
print(complexx.imag)   #to print imaginary part
print(complexx.dtype)  #data type is also complex

com1 = np.array([4 +9j])
com2 = np.array([5 + 6j])
print(com1 +com2)  #this is the addition of two complex numbers
