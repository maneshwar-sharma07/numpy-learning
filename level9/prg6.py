import numpy as np

arr=np.array([1,222,33,222,33,2,1,3])
for i in range(0,len(arr)):
    count=0
    for j in range(0,len(arr)):
        if arr[i]==arr[j] and i!=j:
          count+=1

    if(count==0):
        print(arr[i],end=" ")


""""
this can also be done using built in function to reduce time complexity


vals,counts = np.unique(arr,return_counts=True)
unique_elements = vals[counts==1]

print(unique_elements)

"""





