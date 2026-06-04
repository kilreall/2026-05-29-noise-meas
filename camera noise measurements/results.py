import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import cv2
import os

# constants and variables declaration
folder_path = 'atoms'
all_items = os.listdir(folder_path)
names = {f for f in all_items if f.endswith('.png')}

counts = np.array([[0, 0]])
for name in names:
    frame = cv2.imread(rf'atoms\{name}', cv2.IMREAD_GRAYSCALE)
    data = frame.ravel()
    val_1 = np.sum(data)
    val_0 = 52 * 52 - val_1
    counts = np.append(counts, [[val_0, val_1]], axis=0)

counts_aver = np.mean(counts, axis=0)
print(counts_aver)

# simulations
counts = np.array([[0, 0]])
total = np.array([])
for name in range(1000):
    frame = np.random.normal(loc=1.1, scale=0.22, size=(52, 52)).astype(int)
    for i in range(52):
        for ii in range(52):
            if frame[i][ii] < 0:
                frame[i][ii] = 0
    data = frame.ravel()
    val_1 = np.sum(data)
    val_0 = 52 * 52 - val_1
    counts = np.append(counts, [[val_0, val_1]], axis=0)
    total = np.append(total, val_1)

counts_aver = np.mean(counts, axis=0)
print(counts_aver)

# load exp data
_, noise = np.loadtxt('readout_noise_44x44.csv', delimiter=',', skiprows=1, unpack=True)
noise = noise[:1000]

print(f'Exp STD: {np.std(noise):.0f}, Sim STD: {np.std(total):.0f}')

print(int(np.mean(noise)))

# plot
fig, ax = plt.subplots()

ax.plot(noise)
ax.plot(total)
# ax.imshow(frame)
#ax.plot(xdata[:10], counts[:10], marker='o')

plt.show()
