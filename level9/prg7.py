import numpy as np

arr=np.array([1,2,3,3,4,4,5,2,2,4,4,4,4,4,5,5,5])

values,counts=np.unique(arr,return_counts=True)

print("Unique values: ",values)
print("Counts: ",counts)
