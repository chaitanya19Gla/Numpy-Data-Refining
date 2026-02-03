#Advance numpy
#uderstanding the concept of insert in 1D and 2D array
import numpy as np 

arr = np.array([10,20,30,40])

newArr = np.insert(arr, 1 ,60 , axis=0)

print(newArr)

arr2D = np.array([[10,20,30] , [40,50,60] ,[50,30,10]])

new2D = np.insert(arr2D , 1 , [40,40,40] ,axis=1)
print(new2D)


