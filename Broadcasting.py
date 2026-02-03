import numpy as np

arr = np.array([10,20,30,40])

dis = int(input("enter he value of discount"))

arrNew = arr - (arr*dis/100)

print(arrNew)


