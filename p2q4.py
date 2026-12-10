from cv_helpers import *

gray = load("scanned_document.png", cv2.IMREAD_GRAYSCALE)
sp = salt_pepper(gray, 0.05, seed=0)
sources = {"Original": gray, "S&P noisy": sp, "Median restored": median_filter(sp, 3)}

def norm(a):
    a = np.abs(a)
    return to_u8(255 * a / (a.max() + 1e-9))      # display scaling only

titles = ["Image", "Sobel Gx", "Sobel Gy", "Magnitude", "Laplacian"]
fig, ax = plt.subplots(3, 5, figsize=(16, 10))

for r, (name, im) in enumerate(sources.items()):
    gx, gy = filter2d(im, SX), filter2d(im, SY)
    outs = [im, norm(gx), norm(gy), norm(np.hypot(gx, gy)), norm(filter2d(im, LAP))]
    for c, o in enumerate(outs):
        ax[r, c].imshow(o, cmap="gray", vmin=0, vmax=255)
        ax[r, c].set_title(name + ": " + titles[c], fontsize=8); ax[r, c].axis("off")
plt.tight_layout(); plt.savefig(OUT + "/q2_4_edges.png", dpi=150); plt.show()