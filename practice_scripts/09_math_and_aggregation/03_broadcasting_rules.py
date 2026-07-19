# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 50
# ============================================================

#Broadcasting means NumPy automatically makes a smaller array behave like a larger array so that mathematical operations can be performed.
import numpy as np
brc= np.arange(1,11)
print(brc **3)
                  #this is an example of broadcasting
                  #there are three rules of broadcasting 1 when rows and columns are equal
                  #2 when atleast 1 found in atleast one dimension
                  #3when there is only one element in one side
