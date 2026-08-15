import numpy as np

arr=np.arange(1,10).reshape(3,3)
vector=np.array([10,2,3])

arr=arr/vector
print(arr)