# ============================================================
# NumPy Practice
# Source: All Numpy Practice.ipynb, Cell 66
# ============================================================

import numpy as np

# Sample array
arr = np.array([1, 2, 3, 4, 5])

print("Original Array:")
print(arr)

# Absolute Value
print("\n1. Absolute Value (np.abs)")
print(np.abs(np.array([-1, -2, -3, 4, -5])))

# Exponential (e^x)
print("\n2. Exponential (np.exp)")
print(np.exp(arr))

# Natural Logarithm (ln)
print("\n3. Natural Logarithm (np.log)")
print(np.log(arr))

# Square Root
print("\n4. Square Root (np.sqrt)")
print(np.sqrt(arr))

# Square
print("\n5. Square (np.square)")
print(np.square(arr))

# Cube (Power of 3)
print("\n6. Power (np.power)")
print(np.power(arr, 3))

# Sine
print("\n7. Sine (np.sin)")
print(np.sin(arr))

# Cosine
print("\n8. Cosine (np.cos)")
print(np.cos(arr))

# Tangent
print("\n9. Tangent (np.tan)")
print(np.tan(arr))

# Rounding
print("\n10. Round (np.round)")
decimal = np.array([2.3456, 5.6789, 9.8765])
print(np.round(decimal, 2))

# Ceiling (Round Up)
print("\n11. Ceiling (np.ceil)")
print(np.ceil(decimal))

# Floor (Round Down)
print("\n12. Floor (np.floor)")
print(np.floor(decimal))

# Maximum and Minimum
print("\n13. Maximum and Minimum")
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

# Mean
print("\n14. Mean")
print(np.mean(arr))

# Median
print("\n15. Median")
print(np.median(arr))

# Standard Deviation
print("\n16. Standard Deviation")
print(np.std(arr))

# Variance
print("\n17. Variance")
print(np.var(arr))

# Sum
print("\n18. Sum")
print(np.sum(arr))

# Product
print("\n19. Product")
print(np.prod(arr)) 
