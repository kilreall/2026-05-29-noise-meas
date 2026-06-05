import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def fitf(x, A, B, phi0):
    return A*np.sin(x + phi0) + B

def noisef(normc):
    y = normc
    p0 = [(np.max(y)-np.min(y))/2, np.min(y), 0]

    popt, pcov = curve_fit(fitf, scan, y, p0)


    noise = np.sqrt(pcov[2,2])

    return noise

def B_func(B):
    normc = (sum1 - B) / (sum2 - B) * (sum2[Poi]-B)
    return noisef(normc)

B_funcv = np.vectorize(B_func)

# --------------------
# data initializing
# --------------------
filename = r"interference vs T\data_T_10_ms.csv"
data = np.loadtxt(filename, delimiter=',', skiprows=1, unpack=True)#[:,:1000]

scan = data[3]
sum1 = data[0]
sum2 = data[1]
normd = data[2]

print("B1 max =", np.min(sum1))


# диапазоны B1 и B2
Bm = 0
Bb = np.min(sum1)
B_m = np.linspace(Bm, Bb, 100)
Poi = 0


# --------------------
# draw
# --------------------
fig, ax = plt.subplots(figsize=(8, 8))


ax.plot(B_m, B_funcv(B_m))

ax.set_xlabel('B1')
ax.set_ylabel('noise')

print("B optimal =", B_m[np.argmin(B_funcv(B_m))])

plt.show()