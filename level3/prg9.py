import numpy as np

arr=np.arange(1,7).reshape(2,3)

print(np.max(arr,axis=0))
print(np.min(arr,axis=1))