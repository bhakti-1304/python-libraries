#0-D Array
import numpy as np
arr = np.array(42)
print(arr)

#1-D Array
arr = np.array([1,2,3,4,5])
print(arr)
print(arr.shape)

for x in arr:
    print(x)

#2-D Array
arr = np.array([[1,2,3],[4,5,6]])
print(arr)
print(type(arr))
print(arr.shape)

for x in arr:
    for y in x:
        print(y)

#3-D Array
arr = np.array([[[1,2,3],[4,5,6]],  [[12,12,23],[23,45,67]]])
print(arr)
print(arr.shape)
print(arr.ndim)

for x in arr:
    for y in x:
        for z in y:
            print(z)

#Higher level Array
arr1 = np.array([1,2,3,4],ndmin=5)
print(arr1)
print(arr1.shape)
print("number of dimensions : ",arr1.ndim)


arr2 = np.arange(32).reshape(2, 2, 2, 2, 2)
for x in np.nditer(arr2):
    print(x)

print(arr2)
print("Dimensions:", arr2.ndim)
print("Shape:", arr2.shape)