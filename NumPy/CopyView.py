import numpy as np

#COPY
arr = np.array([1,2,3,4,5,6])
x = arr.copy()
x[0] = 42
print(arr)
print(x)

#VIEW
arr1 = np.array([11,22,33,44,55])
y = arr1.view()
y[0] = 42
print(arr1)
print(y)

print(x.base)
print(y.base)