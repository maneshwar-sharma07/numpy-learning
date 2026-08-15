import numpy as np

arr=np.array([
    [20,30,40,50],
    [10,20,30,40],
    [60,45,76,87]
])

row_sum=arr.sum(axis=1,keepdims=True)

percentage=(arr/row_sum)*100

print(percentage)