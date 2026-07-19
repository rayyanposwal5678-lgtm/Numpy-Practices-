# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 12
# ============================================================

import numpy as np
import sys

# Setup: creating the variables this cell originally depended on
size = 100_000_000
python_list = list(range(size))
numpy_array = np.array(python_list)

import sys
print(f'The size of python list is {sys.getsizeof(python_list) * len(python_list)} bytes')
print(f'The size of np array is {numpy_array.nbytes} bytes')

#there is a huge diff between them in terms of memory execution 
