# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 11
# ============================================================

import numpy as np
import sys

# Setup: creating the variables this cell originally depended on
size = 100_000_000
python_list = list(range(size))
num_arrayy = np.array(python_list)

#how we can check the memory execution diff between python list and numpy array
import sys 
print(f'The size of python list is { sys.getsizeof(python_list) * len(python_list)} bytes')
print(f'The size of numpy array is {num_arrayy.nbytes}')
