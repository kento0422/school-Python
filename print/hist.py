import matplotlib.pyplot as plt
import random

y=[]
for i in range(1000):
    y.append(random.randint(0,100))
plt.hist(y,30)
plt.show()