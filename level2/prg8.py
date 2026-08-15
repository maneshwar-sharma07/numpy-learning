import numpy as np

arr=np.arange(1,10).reshape(3,3)

#print(arr[0,0])
#print(arr[1,1])
#print(arr[2,2])
# A better way to do the above

print(np.diag(arr))