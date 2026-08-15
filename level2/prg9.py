import numpy as np

arr=np.array([1,2,-3,23,-6,-4,-1,24])

arr[arr<0]=0

print(arr)