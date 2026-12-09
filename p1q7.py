from cv_helpers import *

LOWER = np.array([35, 60, 40])     # SAME values as Q4 - do not change
UPPER = np.array([85, 255, 255])
ims = {"Original": load("Peppers.png"),
       "Dark": cv2.imread(OUT + "/dark.png"),
       "Equalized": cv2.imread(OUT + "/equalized.png"),
       "Stretched": cv2.imread(OUT + "/stretched.png")}
masks = {}
for name, im in ims.items():
    if im is None:
        raise FileNotFoundError("Run p1q6.py first: " + name)
    m = cv2.inRange(cv2.cvtColor(im, cv2.COLOR_BGR2HSV), LOWER, UPPER)
    masks[name] = m
    print("%-10s pixels=%7d  ratio=%.2f%%" % (name, (m > 0).sum(), 100 * (m > 0).mean()))
show(list(masks.values()), list(masks.keys()), "q1_7_masks.png")