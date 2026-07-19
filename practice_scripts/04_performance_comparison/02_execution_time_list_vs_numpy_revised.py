# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 8
# ============================================================

#there is too much execution time diff between numpy arrays and python lists 
#lets measure
import numpy as np 
import time 
size = 100_000_000
python_list =list(range(size))


#measure the execution time of python list 
start  = time.time()
squared_list = [x**2 for x in python_list]
end = time.time()
print(f'Time taken by python list to perfrom execution is {end - start} seconds')

# now measure the execution time of numpy array
num_arrayy = np.array(python_list)
start = time.time()
squared_arrayy = num_arrayy * 2
end = time.time()
print(f'Time taken by numpy array to perform execution is {end - start} seconds')
#toooo much time diff between these two
