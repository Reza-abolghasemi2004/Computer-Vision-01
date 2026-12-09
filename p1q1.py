from cv_helpers import *

img = load("Peppers.png")
h, w = img.shape[:2]
c = img.shape[2] if img.ndim == 3 else 1
print("Height x Width :", h, "x", w)
print("Channels       :", c, "| dtype:", img.dtype)
print("Min / Max      :", img.min(), "/", img.max())
for i, name in enumerate("BGR"):
    print(name, "min/max:", img[..., i].min(), img[..., i].max())
print("Channel order read by OpenCV: B, G, R")
show([img], ["Peppers"], "q1_1_original.png")
