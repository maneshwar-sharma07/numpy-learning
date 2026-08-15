
import numpy as np

arr=np.arange(1,10).reshape(3,3)

avg = arr.mean(axis=1)

arr=arr-avg[:,None]
print(arr)
