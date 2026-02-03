import numpy as np

arr = np.array([10,20,30,40,np.nan,60,np.nan])

newR = np.nan_to_num(arr,nan=100)
print(newR)



#if the value is infinite Pos/Neg


array = np.array([10,202,np.inf , 30,np.inf])

newAr = np.nan_to_num(array , posinf=100 , neginf=100)

print(newAr)


