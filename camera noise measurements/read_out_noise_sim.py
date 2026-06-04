import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import cv2


# fit function
def fit_func(x, a, b, c):
    return a * np.sin(x + c) + b


# constants and variables declaration
pass

# data import and preprocessing
frame = np.random.normal(loc=1.1, scale=0.2625, size=(52, 52)).astype(int)
for i in range(52):
    for ii in range(52):
        if frame[i][ii] < 0:
            frame[i][ii] = 0

data = frame.ravel()

# plot
fig, ax = plt.subplots()

#ax.imshow(frame)
ax.hist(data)

plt.show()
