import numpy as np

data = np.array([10,20,30,40,50])

maximum=data.max()
minimum=data.min()

data=(data-minimum)/(maximum-minimum)

print(data)