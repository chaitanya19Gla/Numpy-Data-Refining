import numpy as np

arr = np.array([10,20,20])

newA = np.delete(arr,1)
print(newA)


#2D array



new2D = np.array([[10,20,30],[22,3,45]])

newArr= np.delete(new2D , 1,axis=None)
print(newArr)
