import numpy as np

arr=np.random.randint(1,7,1000)

val,count=np.unique(arr,return_counts=True)
print(arr)
print(count)
