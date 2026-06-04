import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def fitf(x, A, B, phi0):
    return A*np.sin(x + phi0) + B

def noisef(normc):
    y = normc
    p0 = [(np.max(y)-np.min(y))/2, np.min(y), 0]

    popt, pcov = curve_fit(fitf, scan, y, p0)

    A, B, ph0 = popt

    noise = (y - fitf(scan, A, B, ph0))**2
    noise = np.sum(noise)/(len(y)-3)  # 3 степени свободы
    noise = np.sqrt(noise)

    return noise

def B_func(B):
    normc = (sum1 - B) / (sum2 - B)
    return noisef(normc)

B_funcv = np.vectorize(B_func)

# --------------------
# data initializing
# --------------------
filename = r"interference at T=10 ms vs delay\data_50_ms.csv"
data = np.loadtxt(filename, delimiter=',', skiprows=1, unpack=True)

scan = data[3]
sum1 = data[0]
sum2 = data[1]
normd = data[2]

print("B1 max =", np.min(sum1))


# диапазоны B1 и B2
Bm = 0
Bb = np.min(sum1)
B_m = np.linspace(Bm, Bb, 100)



# --------------------
# draw
# --------------------
fig, ax = plt.subplots(figsize=(8, 8))


ax.plot(B_m, B_funcv(B_m))

ax.set_xlabel('B1')
ax.set_ylabel('noise')


plt.show()