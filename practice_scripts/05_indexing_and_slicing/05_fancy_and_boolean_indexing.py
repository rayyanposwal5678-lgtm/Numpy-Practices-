# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 32
# ============================================================

import numpy as np

flat = np.array([ 10 , 20 , 30 , 40 , 50 , 60 , 70 , 80 , 90])
index = [0 , 4 , 3 ,2]
print(flat[index])    #this is called fancy indexing 
print(flat > 20)  #this is called boolean indexing 
print((flat == 40) | (flat > 80 ))   #boolean indexing
print(flat > 0 )     
print(flat[(flat > 40 ) & (flat < 70)])     #this is boolean indexing it returns values
