import numpy as np

arr=np.arange(1,17).reshape(4,4)

print(arr)

for i in range(len(arr)):
    arr[i,i]=0

print(arr)