import numpy as np

arr=np.arange(1,13).reshape(3,4)
print(arr)
arr[:,0:1],arr[:,1:2]=arr[:,1:2].copy(),arr[:,0:1].copy()
print(arr)