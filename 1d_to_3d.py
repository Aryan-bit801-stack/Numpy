#reshape a 1D array of size 9 into a 3×3 matrix
import numpy as np 
#creating 1d array 
arr=np.array([1,2,3,4,5,6,7,8,9])
 #reshaping 1d_array to 3d_array
reshape=arr.reshape(3,3)
print("The new reshaped array is:",reshape)