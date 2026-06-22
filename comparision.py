#Compare the time taken to multiply two Python lists vs. two NumPy arrays
import time
import numpy as np
n = 10

list1 = list(range(n))
list2 = list(range(n))

array1 = np.array(list1)
array2 = np.array(list2)
# Python list multiplication (element-wise using loop)
start = time.time()
result_list = [a * b for a, b in zip(list1, list2)]
list_time = time.time() - start
# NumPy array multiplication
start = time.time()
result_arr = array1 * array2
array_time = time.time() - start
print("List multiplication time:", list_time)
print("NumPy array multiplication time:", array_time)