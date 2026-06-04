import numpy as np 
import matplotlib.pyplot as plt 
from scipy.optimize import curve_fit 

def fitf(x, B1, B2, A, B, ph0):
    ph = x[0]
    N2 = x[1]
    return B1 + (N2-B2)*(A*np.sin(ph+ph0) + B)



# data initializing
filename = r"interference vs T\data_T_10_ms.csv"
data = np.loadtxt(filename, delimiter=',', skiprows=1, unpack=True)#[:, 202*2:202*3]
scan = data[3]
sum1 = data[0]
sum2 = data[1]
normd = data[2]


Bm = 2300
Bb = 3700


# fit
x = np.array([scan, sum2])
y = sum1
p0 = [2580, 2580, (np.max(y)-np.min(y))/2, np.min(y), 0]
lb = [Bm, Bm, -np.inf, 0, -1.5*np.pi]
ub = [Bb, Bb, +np.inf, np.max(sum2)+1000, +1.5*np.pi]
popt, pcov = curve_fit(fitf, x, y, p0=p0, bounds = (lb, ub))
B1, B2, A, B, ph0 = popt

print(f"B1={B1}, B2={B2}")


