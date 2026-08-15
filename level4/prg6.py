import numpy as np

marks=np.array([45,78,92,33,67,88,51])
marks[marks<40]=0
print(marks)