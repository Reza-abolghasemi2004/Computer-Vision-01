from cv_helpers import *

img = load("Peppers.png")
T = 128                      # threshold: change and observe
b, g, r = img[..., 0], img[..., 1], img[..., 2]
gray = to_u8(0.299 * r + 0.587 * g + 0.114 * b)
gray_cv = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
print("max |manual - OpenCV| =", np.abs(gray.astype(int) - gray_cv).max())
binary = np.where(gray > T, 255, 0).astype(np.uint8)
show([img, gray, binary], ["RGB", "Grayscale", "Binary T=%d" % T], "q1_2_types.png")