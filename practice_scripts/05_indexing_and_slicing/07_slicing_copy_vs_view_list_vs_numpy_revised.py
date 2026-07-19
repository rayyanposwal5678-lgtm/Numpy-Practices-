# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 34
# ============================================================

import numpy as np

#there is a slicing diff between python list and numpy array 
listt  = [1,2,5,7,5,6,9]
sub_listt = listt[2:5]
sub_listt[0] = "five"
print(sub_listt) #you note one thing ..change only occur in sub list not in the real list 
print(listt)   #python automatically creates a copy 
print()
#but numpy does not create any copy 
num_rry = np.array(listt)
print(num_rry)

sub_rry = num_rry[3:6]
print(sub_rry)
sub_rry[0] = 898      #you note the thing it also changes the real array so 
print(sub_rry)   #to avoid this thing we use copy function that creates copy like python 
print(num_rry)
