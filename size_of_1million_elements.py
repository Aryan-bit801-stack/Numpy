#Find the memory size of a NumPy array with 1 million elements
import numpy as np
arr=np.array([1,])
size=arr.nbytes  #this is the memory  size of single element 
print("Size of memory required to  store  single element is(in bytes):",size)
#for memory sizee of  1 million 
new_size=size*1000000
print("memory size required to store 1 million elements is(in bytes) :",new_size)
