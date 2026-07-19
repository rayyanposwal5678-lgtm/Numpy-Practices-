# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 9
# ============================================================

import numpy as np 
import time

start = time.time()
python_list = list(range(1,10))
cubic_list = [x**3 for x in python_list]
end = time.time()
print(f'Time taken by python list is {end - start} seconds')

start = time.time()                  #too much diff between execution times
np_ar = np.array(python_list)
cubic_array = np_ar * 3
end = time.time()
print(f'Time taken by np array is {end - start} seconds')
