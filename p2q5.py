from cv_helpers import *

gray = load("scanned_document.png", cv2.IMREAD_GRAYSCALE)
noisy = {"Salt&Pepper": salt_pepper(gray, 0.05, seed=0),
         "Gaussian": gaussian_noise(gray, 0, 25, seed=0)}
print("%-12s %-9s %-10s %-10s %s" % ("Noise", "Filter", "PSNR-man", "PSNR-cv", "max|diff|"))
for nm, im in noisy.items():
    pairs = {"Mean": (to_u8(filter2d(im, np.ones((3, 3)) / 9)), cv2.blur(im, (3, 3))),
             "Gaussian": (to_u8(filter2d(im, gauss_kernel(5, 1.0))), cv2.GaussianBlur(im, (5, 5), 1.0)),
             "Median": (median_filter(im, 3), cv2.medianBlur(im, 3))}
    for fn, (m, l) in pairs.items():
        print("%-12s %-9s %-10.2f %-10.2f %d" % (nm, fn, psnr(gray, m), psnr(gray, l),
                                                  np.abs(m.astype(int) - l.astype(int)).max()))

# Edge filters: same kernels, compared in float
sx_cv = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
lap_cv = cv2.Laplacian(gray, cv2.CV_64F, ksize=1)
print("Sobel-x  max diff:", np.abs(filter2d(gray, SX) - sx_cv).max())
print("Laplacian max diff:", np.abs(filter2d(gray, LAP) - lap_cv).max())