import numpy as np
arr=np.arange(1,13).reshape(3,4)

rowMax=arr.max(axis=1)
rowMin=arr.min(axis=1)

print(rowMax)
print(rowMin)