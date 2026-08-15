import numpy as np
arr=np.arange(1,13).reshape(3,4)

rowMax=arr.argmax(axis=1)

print(arr)
print(rowMax)
