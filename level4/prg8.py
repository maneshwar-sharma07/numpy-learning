import numpy as np

arr=np.array([1,2,3,4,-5])

result=arr[arr<0]
if len(result)==0:
    print("All the elements in the array are positive")
else:
    print("Not All the elements in the array are positive")