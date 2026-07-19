# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 51
# ============================================================

#   ARRAY ATTRIBUTES
import numpy as np

arr = np.array([[10,20,30],
                [40,50,60]])

print("Shape:", arr.shape)
print("Dimensions:", arr.ndim)
print("Size:", arr.size)
print("Data Type:", arr.dtype)
print("Item Size:", arr.itemsize)
print("Total Bytes:", arr.nbytes)
print("Transpose:\n", arr.T)

#itemsize	"Memory for one number? that how many bytes one element occupies"	
#nbytes	"Memory for the whole array?"	48 bytes
