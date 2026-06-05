import numpy as np 
import matplotlib.pyplot as plt 
from scipy.optimize import curve_fit 

def fitf(x, A, B, phi0):
    return A*np.sin(x + phi0) + B


# data initializing
filename = r"interference vs T\data_T_10_ms.csv"
data = np.loadtxt(filename, delimiter=',', skiprows=1, unpack=True)#[:, 202*2:202*3 - 150]
scan = data[3]
sum1 = data[0]
print("Bmax =", np.min(sum1))
sum2 = data[1]
normd = data[2]

# adjusting
B0 = 2185
B1 = 2620
B2 = 3544
Poi = 0
normc = (sum1-B1)/(sum2-B2) * (sum2[Poi]-B2)
print("normc =", normc)

# fit
y = normc
p0 = [(np.max(y)-np.min(y))/2, np.min(y), 0]
popt, pcov = curve_fit(fitf, scan, y, p0)
A, B, ph0 = popt
ds = np.sqrt(pcov[2,2])

# noise
cam_noise = 9.9 # в единицах камеры
cnoise = cam_noise*np.sqrt(normc**2+1)/(sum2-B2)
cnoise = np.sum(cnoise**2)/len(normc)
cnoise = np.sqrt(cnoise)
print("cam norm noise =", cnoise) # only norm

noise = (y - fitf(scan, A, B, ph0))**2
noise = np.sum(noise)/(len(y)-3) # 3 - степени свободы фита
noise = np.sqrt(noise)
print("noise =", noise)
print("phase noise =", ds)


# draw
fig, ax = plt.subplots(figsize=(8,8))

ax.plot(scan, y, label="exp", color="red")
ax.plot(scan[:202], fitf(scan[:202], A, B, ph0), label='fit', color='blue')

plt.show()