import numpy as np 
import matplotlib.pyplot as plt 
from scipy.optimize import curve_fit 

filename = r"interference at T=10 ms vs delay\data_20_ms.csv"
data = np.loadtxt(filename, delimiter=',', skiprows=1, unpack=True)[:, 0:500]
scan = data[3]
sum1 = data[0]
sum2 = data[1]
normd = data[2]

y = sum1
print("noise", np.std(y))

plt.plot(scan, y)

plt.plot(scan, sum2)

print("Sum2mean", np.min(sum2))

plt.show()