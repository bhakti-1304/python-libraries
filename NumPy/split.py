import numpy as np

arr = np.array([1,2,3,4,5,6,7,8])

x = np.where(arr==4)
print(x)

x = np.where(arr%2==1)
print(x)

x = np.where(arr%2==0)
print(x)

x = np.searchsorted(arr,7)
print(x)

x = np.searchsorted(arr,7,side='right')
print(x)

newarr = np.array_split(arr,3)
print(newarr)

newarr = np.array_split(arr,4)
print(newarr)

print(newarr[0])
print(newarr[1])

arr = np.array([[1,2],[3,4],[5,6],[7,8],[9,10],[11,12]])
newarr = np.array_split(arr,2)
print(newarr)

arr = np.array([[[1,2,3],[2,3,4]],[[43,32,32],[22,46,78]]])
newarr = np.array_split(arr,3)
print(newarr)

arr = np.array([[11,12,13],[14,15,16],[17,18,19],[1,2,3],[4,5,6],[7,8,9]])
newarr = np.array_split(arr,3,axis=0)
print(newarr)