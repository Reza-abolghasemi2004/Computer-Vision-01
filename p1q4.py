from cv_helpers import *

img = load("Peppers.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# 1) probe a patch inside a green pepper (choose y0:y1, x0:x1 by viewing the image)
y0, y1, x0, x1 = 100, 140, 200, 240
patch = hsv[y0:y1, x0:x1].reshape(-1, 3)
print("H,S,V 2nd/98th percentiles:\n", np.percentile(patch, [2, 98], axis=0))

# 2) bounds: starting guess -- REFINE after looking at the mask
LOWER = np.array([35, 60, 40])
UPPER = np.array([85, 255, 255])
mask = cv2.inRange(hsv, LOWER, UPPER)
result = cv2.bitwise_and(img, img, mask=mask)
print("mask pixels:", int((mask > 0).sum()))
show([img, hsv, mask, result], ["Original", "HSV (as raw array)", "Binary mask", "Green only"], "q1_4_green.png")