import numpy as np
arr1=np.array([1,2,3,5,6,])
#Broadcasting :
result=arr1+10
print("The new array afer Broadcasting:\n",result)

#Broadcasting with two arrays
arr2=np.array([5,6,3,2,6])
result2=arr1+arr2
print("After Broadcasting with two array:\n",result2)

# Broadcasting 2d and 1d array
arr3=np.array([[1,2,3,4,5],[6,7,8,9,10]])
result3=arr3+arr1 
print("After broadcasting with 2d and 1d array:\n",result3)