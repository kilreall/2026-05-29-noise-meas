import numpy as np 
import matplotlib.pyplot as plt 


# data initializing
filename = r"interference at T=10 ms vs delay\data_20_ms.csv"
data = np.loadtxt(filename, delimiter=',', skiprows=1, unpack=True)#[:, 202*2:202*3]
scan = data[3]
sum1 = data[0]
sum2 = data[1]
normd = data[2]

N2 = np.mean(sum2)
N1 = sum1[300]
s = 16

B = np.linspace(0, np.min(sum1), 10000)

sy2 = s**2*(1/(N2-B)**2 + (N1-B)**2/(N2-B)**4)
sy = np.sqrt(sy2)

plt.plot(B, sy)

plt.show()