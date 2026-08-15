import numpy as np

prices = np.array([
    [100,200,300],
    [150,250,350]
])

vector=np.array([10,20,30])
vector=1-(vector/100)


prices=prices*vector

print(prices)