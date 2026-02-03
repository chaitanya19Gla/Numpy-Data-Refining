#Slicing and indexing in python
import numpy as np
arr = np.array([10, 20, 30, 40, 50])

print(arr[1])      
print(arr[1:4])


arr2 = np.array([2,3,4,5,5])
print(arr2.ndim)
print(arr2[:2])


arr3 = arr2+5

print(arr3)

print(arr2/2)

print(arr2+arr3)


