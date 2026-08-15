import numpy as np

arr=np.arange(1,10).reshape(3,3)
avg=np.mean(arr,axis=0)

arr=arr-avg
print(arr)