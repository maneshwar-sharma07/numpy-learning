import numpy as np

arr=np.array([-2,-1,3,4,-4,6,0,5,-6,0])

arr[arr>0]=1
arr[arr<0]=-1
arr[arr==0]=0

print(arr)