# Broadcasting 
# Broadcasting in NumPy means automatically expanding smaller arrays so they can match the shape of larger arrays during arithmetic operations (like addition, subtraction, multiplication, etc.), without actually copying the data.

# prices1 = [100,200,300]
# discount = 10
# final_prices = []
# for price in prices:
#     final_price = price - (price *discount/100)
#     final_prices.append(final_price)
#     print(final_prices)
#     # but this method is slow 


import numpy as np
prices2 = np.array([100,200,300,400])
discount = 10

final_prices2 = prices2 - (prices2*discount/100)

print(final_prices2)
# How numpy handles arrays of diff diff shapes

# three rules of broadcasting
# 1 matching dimensions
# 2 expanding single elements
# like [1,2,3] + 10 = [11,12,13] 
# 3 incompatible shapes 
# shapes should match 



arrayy = np.array([1,2,3,4,5,6,7,8,9])
result = arrayy * 2
print(result)


# 1d to 2d array 
matrix = np.array([[1,2,3],[4,5,6]])
vector = np.array ([10,20,30])

result2 = matrix + vector
print(result2)


# arr1 = np.array([1,2,3],[4,5,6])

# arr2 = np.array([1,2])

# print(arr1 + arr2) #could not be broadcast and give you error
# beacause dim does not match 
# only solution is reshape



# Vectorization 
# Vectorization means performing operations on entire arrays (vectors, matrices) at once without using loops.

list1 = [1,2,3]
list2 = [4,5,6]

result = [x+y for x,y in zip(list1,list2)]
print(result)
# this method is slow 


arr5 = np.array([1,2,3])
arr6 = np.array([4,5,6])
resultf = arr5 + arr6
print(resultf)
# this is fast vectorization 


arr8 = np.array([10,20,30])
multiplied = arr8 * 3
print(multiplied)


# Vectorization	Performing operations on entire arrays (vectors, matrices) at once without using loops.
# Broadcasting	Automatically expanding smaller arrays so they match the shape of larger arrays during operations.