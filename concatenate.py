import numpy as np

#Concatenate the arrays

a1 = np.array([10,20,20])
a2 = np.array([30,20,10])

newAr = np.concatenate((a1 , a2))
print(newAr)
