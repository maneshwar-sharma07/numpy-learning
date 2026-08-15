import numpy as np

marks=np.random.randint(0,101,500).reshape(100,5)

print(marks.mean())
print(marks.max())
print(marks.min())
print(marks.mean(axis=0))