import numpy as np
arr=np.arange(1,13).reshape(3,4)

columnMax=arr.max(axis=0)
columnMin=arr.min(axis=0)

print(columnMax)
print(columnMin)