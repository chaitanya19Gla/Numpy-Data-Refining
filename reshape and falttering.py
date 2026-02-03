#Reshaping and flatteriing


#if the dimension can be possible ussing the present element then use reshaping else not

import numpy as np

arr = np.array([10,20,30,40])
arr1 = arr.reshape(2,2)
print(arr1)


#FLATEEN ANF REVEK MAKES ARRAT INTO 1D THATS IT BUT THE FATTEN MAKE A COPY AND FKAT MAJES A IN MEMORY OF IT
arr2 = np.array([10,20,30,40])
print(arr2.flatten())
print(arr2.ravel())
