import numpy as np
import matplotlib.pylab as plt
# LR, ES, GL
viertel = [0.002, 0.108, 0.219, 0.324, 0.434, 0.538, 0.650, 0.748]
voll = [0.002, 0.428, 0.870, 1.330, 1.745,2.19, 2.617, 3.021]
weight = [0, 50, 100, 150, 200, 250, 300, 350]
viertel_grad =1.5 
voll_grad = 8.75

result = list(map(lambda x: x * viertel_grad/1000, weight))
result_2 = list(map(lambda x: x * voll_grad/1000, weight))

fig, ax = plt.subplots()
ax.set_xlabel("Gewicht/g")
ax.set_ylabel("Spannung/V")
ax.plot(weight,result,color="blue")
ax.plot(weight,result_2,color="red")
