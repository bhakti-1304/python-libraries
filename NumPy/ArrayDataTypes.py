import numpy as np

arr = np.array([1,2,3,4,5,6,7,8,9,10])
print(arr.dtype)

arr = np.array(['apple','banana','cherry','dragonfruit','kiwi'])
print(arr.dtype)

#Creating Array with defined datatype
arr = np.array([1,2,3,4],dtype='S')
print(arr)
print(arr.dtype)

arr = np.array([1,2,3,4],dtype='i4')
print(arr)
print(arr.dtype)

#Converting datatype
arr1 = np.array([1.1,1.2,1.3])

newarr = arr1.astype('i')
newarr1 = arr1.astype(int)
newarr2 = arr1.astype(bool)

print(newarr)
print(newarr2)
print(newarr.dtype)
print(newarr1.dtype)
print(newarr2.dtype)

print(arr1.dtype)

arrd = np.array([-1,0,1])
newarrd = arrd.astype(bool)
print(newarrd)