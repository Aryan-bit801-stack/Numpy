#Use fancy indexing to extract even numbers from [1,2,3,4,5,6,7,8]

import numpy as np 
arr=np.array([1,2,3,4,5,6,7,8])
#using fancy indexing to print even numbers 
indexes=[1,3,5,7]
print(" even numbers in given array are :",arr[indexes])

#boolean masking
mask=arr>4
print("Elements having value greator than 4 are:",arr[mask])