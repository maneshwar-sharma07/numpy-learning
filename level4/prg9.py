import numpy as np

temp = np.array([32,35,29,40,38,25,31])

result=temp[temp>35]
print(result)

totalTemp=temp.sum()
averageTemp=totalTemp//len(temp)
print(averageTemp)

result=temp[temp>30]
print(len(result))
