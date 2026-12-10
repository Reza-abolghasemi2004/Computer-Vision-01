from cv_helpers import *


gray = load("scanned_document.png", cv2.IMREAD_GRAYSCALE)
sp = salt_pepper(gray, density=0.05, seed=0)
ga = gaussian_noise(gray, mean=0, sigma=25, seed=0)
cv2.imwrite(OUT + "/q2_sp.png", sp); cv2.imwrite(OUT + "/q2_gauss.png", ga)
show([gray, sp, ga], ["Original", "Salt&Pepper d=0.05", "Gaussian s=25"], "q2_1_noise.png")
print("noisy pixel ratio (S&P):", np.mean(sp != gray))