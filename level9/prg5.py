import numpy as np

arr=np.array([1,2,3,4,5])

first_minimum=arr.min()
second_minimum=float('inf')
third_minimum=float('inf')


n=len(arr)

for i in range(0,n):
   if arr[i]<second_minimum and arr[i]!=first_minimum:
      third_minimum=second_minimum
      second_minimum=arr[i]
   elif arr[i]<third_minimum and arr[i]!=second_minimum and arr[i]!=first_minimum:
      third_minimum=arr[i]


print(first_minimum)
print(second_minimum)
print(third_minimum)
