# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 10
# ============================================================

import time as t
import numpy as np
size = 100_000_000
python_list = list(range(size))
start = t.time()
squared_list  = [x**2 for x in python_list]
end = t.time()
print(f'Time taken by python list is {end-start}seconds')


numpy_array = np.array(python_list)
start = t.time()
squared_array = numpy_array *2
end = t.time()
print(f'time taken by numpy array is {end - start}seconds')


#this is how we can check the execution time between numpy array and python lists
