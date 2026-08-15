import numpy as np
arr=np.arange(1,13).reshape(3,4)

totalSum=arr.sum()
rowSum=arr.sum(axis=1)
columnSum=arr.sum(axis=0)

print(totalSum)
print(rowSum)
print(columnSum)