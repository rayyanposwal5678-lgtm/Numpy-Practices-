import numpy as np
arr = np.array([1,2,np.nan,4,np.nan,6])

print(np.isnan(arr))   #used to detect missing values

# print(np.nan == np.nan)   #not

clean_data = arr[~np.isnan(arr)]  #remove nan values and only print real values
print(clean_data)


# replace values 
filled_data = np.nan_to_num(arr, nan=8)  #it will replace by default zero
print(filled_data)


# replace infinity values 
arr2 =np.array([1,np.inf,-np.inf,np.nan])
fill_inf_values = np.nan_to_num(arr2,nan=2,posinf=100,neginf=-100)

print(fill_inf_values)
