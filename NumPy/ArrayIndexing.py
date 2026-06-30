import numpy as np

#Accessing 1-D Array
arr = np.array([1,2,3,4,5])
print(arr[0])
print(arr[1] + arr[2])

#Accessing 2-D Array
arr1 = np.array([[11,12,13,14],[21,22,23,24]])
print(arr1[0,1])
print(arr1[1,3])
print(arr1[1,-2])

#Accessing 3-D elements
arr2 = np.array([[[1,2,3],[7,8,9]],[[23,21,24],[76,89,54]]])
print(arr2[1,1,1])
print(arr2[1,1,-3])
