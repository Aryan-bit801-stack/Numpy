#Demonstrate the built in mathematical functions provided by numpy 
import numpy as np 
arr=np.array([1,3,5,7,9])

mean=np.mean(arr)
print("Mean of given array is:",mean)

median=np.median(arr)
print("Median of given array is:",median)

min=np.min(arr)
print("Minimum number in given array is:",min)
#Printing index of min number 
idx_min=np.argmin(arr)
print("Index of minimum number in array is:",idx_min)

max=np.max(arr)
print("Maximum number in  given array is:",max)
#Printing index of max number
idx_max=np.argmax(arr) 
print("Index of maximum number in array is:",idx_max)

average=np.average(arr)
print("average of given arrayy is:",average)

mod=np.mod(arr,2)
print("mod given array is:",mod)

sum=np.sum(arr)
print("Sum of all elements of array is:",sum)

variation=np.std(arr)  # returns the standard variation of array
print("Standard variation of array is:",variation)

variance=np.var(arr)   #it gives the variance of array
print("The variance of given array is:",variance)

product=np.prod(arr)
print("The product of  array is:",product)

percentile=np.percentile(arr,3)
print("The percentile of array is:",percentile)

cumsum=np.cumsum(arr)
print("Cumulative sum of an array is:",cumsum)

log=np.log(arr)
print("The natural logrithm of array is:",log)

exponetial=np.exp(arr)
print("The exponetial power of array is:",exponetial)