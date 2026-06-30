import numpy as np

#Slicing 1-D Array
arr = np.array([1,2,3,4,5,6,7])
print(arr[1:5])
print(arr[4:])
print(arr[:4])
print(arr[-3:-1])
print(arr[1:6:2])
print(arr[::2])

#Slicing 2-D Array
arr1 = np.array([[1,2,3,4,5,6],[4,5,6,7,8,9]])
print(arr1[1,1:5])
print(arr1[0:2,2])
print([arr1[0:2,1:4]])