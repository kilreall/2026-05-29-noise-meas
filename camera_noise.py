import numpy as np 
import matplotlib.pyplot as plt 
from scipy.optimize import curve_fit 

filename = r"interference vs T\data_T_10_ms_closed_camera.csv"
data = np.loadtxt(filename, delimiter=',', skiprows=1, unpack=True)[:, 1950:2450]
scan = data[3]
sum1 = data[0]
sum2 = data[1]
normd = data[2]

y = sum1
print("noise", np.std(y))

plt.plot(scan, y)

plt.show()