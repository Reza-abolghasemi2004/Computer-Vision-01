from cv_helpers import *

img = load("Peppers.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
B, G, R = cv2.split(img)
H, S, V = cv2.split(hsv)
show([R, G, B], ["R", "G", "B"], "q1_3_rgb.png")
show([H, S, V], ["H (0-179)", "S (0-255)", "V (0-255)"], "q1_3_hsv.png")
print("H range:", H.min(), H.max())