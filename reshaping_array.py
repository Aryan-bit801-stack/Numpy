import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.shape) #prints the shape of array
# Change shape
reshaped = arr.reshape((3, 2)) 
print("This is reshaped array :",reshaped)

# Converting 2D → 1D
flattened = arr.flatten() 
print(flattened) 
