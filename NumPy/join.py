import numpy as np

#Concatenating 1-D Array
arr = np.array([1,2,3,4,5])
arr1 = np.array([6,7,8,9,10])

arr2 = np.concatenate((arr,arr1))
print(arr2)

arr3 = np.stack((arr,arr1),axis=0)
print(arr3)

arr4 = np.stack((arr,arr1),axis=1)
print(arr4)

arr5 = np.hstack((arr,arr1))
print(arr5)

arr6 = np.vstack((arr,arr1))
print(arr6)

arr7 = np.dstack((arr,arr1))
print(arr7)

#Cocatenating 2-D array
arr1 = np.array([[1,2,3],[4,5,6]])
arr2 = np.array([[11,12,13],[21,22,32]])
arr = np.concatenate((arr1,arr2),axis=1)
print(arr)
arr = np.concatenate((arr1,arr2),axis=0)
print(arr)