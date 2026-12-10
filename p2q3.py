from cv_helpers import *

gray = load("scanned_document.png", cv2.IMREAD_GRAYSCALE)

noisy = {"SaltPepper": salt_pepper(gray, 0.05, seed=0),
         "Gaussian": gaussian_noise(gray, 0, 25, seed=0)}

filters = {"Mean 3x3": lambda im: to_u8(filter2d(im, np.ones((3, 3)) / 9)),
           "Gaussian 5x5 s=1": lambda im: to_u8(filter2d(im, gauss_kernel(5, 1.0))),
           "Median 3x3": lambda im: median_filter(im, 3)}

for nname, im in noisy.items():
    res = [f(im) for f in filters.values()]
    show([im] + res, ["Noisy"] + list(filters), "q2_3_%s.png" % nname)
    for fname, r in zip(filters, res):
        print("%-11s %-17s PSNR=%.2f dB" % (nname, fname, psnr(gray, r)))