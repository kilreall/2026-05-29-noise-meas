import numpy as np 
import matplotlib.pyplot as plt 
from scipy.optimize import curve_fit 

filename = r"interference at T=10 ms vs delay\data_30_ms.csv"
data = np.loadtxt(filename, delimiter=',', skiprows=1, unpack=True)
scan = data[0]
sum1 = data[1]


def fitf(x, w, A, B, phi):
    return A*np.cos(w*x+phi)+B

y = sum1
p0 = [2*np.pi/200, np.max(y)/2-np.min(y)/2, np.min(y), 0]
popt, pcov = curve_fit(fitf, scan, sum1, p0=p0)
w, A, B, phi = popt
ds = np.sqrt(pcov[3,3])

plt.plot(scan, y)
plt.plot(scan, fitf(scan, w, A, B, phi))

noise = (y - fitf(scan, w, A, B, phi))**2
noise = np.sum(noise)/(len(y)-3) # 3 - степени свободы фита
noise = np.sqrt(noise)
print("noise =", noise)
print("phase noise =", ds)

plt.show()