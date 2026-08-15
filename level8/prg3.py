import numpy as np

arr=np.arange(1,10).reshape(3,3)
vector=np.array([10,20,30])
arr=arr*vector[:,None]

print(arr)