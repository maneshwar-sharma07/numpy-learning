import numpy as np

arr=np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])
sum1=0
sum2=0
for i in range(0,len(arr)):
    sum1=sum1+arr[i,i]
    sum2=sum2+arr[i,len(arr)-i-1]


print(sum1)
print(sum2)
print(sum1+sum2)