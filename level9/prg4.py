import numpy as np

arr=np.array([1,2,3,4,5])

first_maximum=arr.max()
second_maximum=0
third_maximum=0


n=len(arr)

for i in range(0,n):
   if arr[i]>second_maximum and arr[i]!=first_maximum:
      third_maximum=second_maximum
      second_maximum=arr[i]
   elif arr[i]>third_maximum and arr[i]!=second_maximum and arr[i]!=first_maximum:
      third=arr[i]


print(first_maximum)
print(second_maximum)
print(third_maximum)
