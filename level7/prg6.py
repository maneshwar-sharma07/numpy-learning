import numpy as np
arr=np.arange(1,13).reshape(3,4)


columnMin=arr.argmin(axis=0)

print(columnMin)