# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 7
# ============================================================

#Execution diff between numpy array and list 
import numpy as np 
import time

size = 100_000_000

python_list = list(range(size))
start = time.time()
squere_list = [x**2 for x in python_list]
end = time.time()
print(f'time taken by python list is {end - start } seconds')


np_arr = np.array(python_list)

start = time.time()
square_nparr = np_arr * 3
end = time.time()
print(f'time taken by np array to perform execution is {end - start} seconds')
