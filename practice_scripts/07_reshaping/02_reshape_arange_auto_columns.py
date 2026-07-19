# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 53
# ============================================================

import numpy as np

#this is the reshaping of array 
reshp = np.arange(1,11)
reshapedd = reshp.reshape(5 , -1) #means it should be five rows and col depends on you
print(reshapedd)
