# changing datatypes
import numpy as np

array = np.array([1, 2, 3], dtype=np.float32) 
print(array.dtype) 

# Convert float to int
array_int = array.astype(np.int32) 
print(array_int)
