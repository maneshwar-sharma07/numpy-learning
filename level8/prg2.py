import numpy as np

arr=np.arange(1,10).reshape(3,3)
print(arr)
vector=np.array([10,20,30])

# This was the approach i thought and is also correct but not optimal in term of time complexity for large arrays
#arr=arr.T
#arr=arr+vector
#arr=arr.T

#Hence this approach is better

arr=arr+vector[:,None]

# Or you can also do this

# arr=arr+vector.reshape(3,1)

print(arr)