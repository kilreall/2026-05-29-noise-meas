import numpy as np 
import matplotlib.pyplot as plt 
from scipy.optimize import curve_fit
from scipy.optimize import differential_evolution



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

def B_func(B1, B2):
    denom = sum2 - B2

    if np.any(np.abs(denom) < 1e-8):
        return np.inf

    normc = (sum1 - B1) / denom

    if not np.all(np.isfinite(normc)):
        return np.inf

    return noisef(normc)

def objective(x):
    B1, B2 = x
    return B_func(B1, B2)

# data initializing

filename = r"interference vs T\data_T_8_ms.csv"
data = np.loadtxt(filename, delimiter=',', skiprows=1, unpack=True)

scan = data[3]
sum1 = data[0]
sum2 = data[1]
normd = data[2]

Bm = 0
Bb = np.min(sum1)

x0 = [2580,2580]
bounds = [(Bm, Bb), (Bm, Bb)]
res = differential_evolution(objective, x0=x0, bounds=bounds, seed=42,
    popsize=15,
    maxiter=100,
    polish=True
)

print(res.x)   # оптимальные B1, B2
print(res.fun) # минимальный noise
