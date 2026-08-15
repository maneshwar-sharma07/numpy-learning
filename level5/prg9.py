import numpy as np

sales = np.array([
    [100,120,130,110],
    [200,180,220,210],
    [150,160,170,180]
])

productSale=sales.sum(axis=1)
monthSale=sales.sum(axis=0)
print(productSale)
print(monthSale)
bestProduct=np.argmax(productSale)+1
bestMonth=np.argmax(monthSale)+1
print(bestProduct)
print(bestMonth)