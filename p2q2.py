import numpy as np

from cv_helpers import *

patch = np.array([[1,2,3,4,5],[6,7,8,9,1],[2,3,4,5,6],[7,8,9,1,2],[3,4,5,6,7]])
mean_k = np.ones((3, 3)) / 9

print("mean      :", filter2d(patch, mean_k)[2, 2])
print("correlate :", filter2d(patch, SX)[2, 2])
print("convolve  :", filter2d(patch, SX, flip=True)[2, 2])
assert abs(filter2d(patch, mean_k)[2, 2] - 6.0) < 1e-9

for size in (3, 5, 7):
    k = np.ones((size, size)) / size**2
    print(size, "x", size, "-> output shape:", filter2d(patch, k).shape)

try:
    filter2d(patch, np.ones((4, 4)))
except ValueError as e:
    print("OK, even kernel rejected:", e)