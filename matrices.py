# operation on matrices

import numpy as np 
arr1=np.array([[1,2],[4,5,],])
arr2=np.array([[7,8],[11,12],])
sum=arr1+arr2
print("the sum of both the matrices is:\n",sum)

#inverse of matrices
inv_matrix=np.linalg.inv(arr1)
print("Inverse of a matrices is:\n",inv_matrix)

#transpose of matrix
trans_matrix=np.linalg.matrix_transpose(arr1)
print("Transpose of a matrix is:",trans_matrix)

#determinant of matrix
det_matrix=np.linalg.det(arr1)
print("Determinant of matrix is:",det_matrix)

#multiplication of matrix
mult_matrix=arr1*arr2
print("Element wise multiplication",mult_matrix)

multi_matrix=np.matmul(arr1,arr2)
print("Matrix multiplication:",multi_matrix)