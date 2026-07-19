# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 14
# ============================================================

import numpy as np
import sys

# Setup: creating the variables this cell originally depended on
size = 100_000_000
python_list = list(range(size))
numpy_array = np.array(python_list)

import sys 
print(f'The size of python list is {sys.getsizeof(python_list) *len(python_list)} bytes')
print(f'The size of numpy array is {numpy_array.nbytes} bytes')
