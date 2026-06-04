import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import cv2
import os

# load exp data
_, noise = np.loadtxt('noise_20_ms.csv', delimiter=',', skiprows=1, unpack=True)
noise = noise[:1000]

print(f'Exp STD: {np.std(noise):.0f}, Mean:{np.mean(noise):.0f}')

# plot
fig, ax = plt.subplots()

ax.plot(noise)
# ax.imshow(frame)
#ax.plot(xdata[:10], counts[:10], marker='o')

plt.show()
