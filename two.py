import numpy as np

arr = np.array([20,203,20])
print(arr)

zero = np.ones((3,4))
print(zero)

#custom
narr = np.full((2,2),19)
print(narr)

#2d array

arr2 = np.array([[10,20,20],[20,46,79]])
print(arr2)
print(arr2.ndim)
print(arr2.shape)
print(arr2.size)
print(arr2.dtype)


a = np.arange(0 , 10 ,2)
print(a)

r = np.linspace(0,1,5)
print(r)



id = np.eye(4)
print(id)


arr1 = np.array([10,20,30])

print(arr1[1])
