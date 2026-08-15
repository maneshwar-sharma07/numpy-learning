import numpy as np
arr=np.arange(1,13).reshape(3,4)
rowMean=arr.mean(axis=1)
columnMean=arr.mean(axis=0)

print(rowMean)
print(columnMean)