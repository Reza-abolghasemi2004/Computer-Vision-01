from cv_helpers import *

gray = cv2.cvtColor(load("Peppers.png"), cv2.COLOR_BGR2GRAY)

def change_contrast(g, a):
    m = g.mean()
    print(m)
    return to_u8(m + a * (g.astype(np.float64) - m))   # linear stretch around the mean

variants = [("Original", gray), ("High contrast a=1.5", change_contrast(gray, 1.5)),
            ("Low contrast a=0.5", change_contrast(gray, 0.5))]
fig, ax = plt.subplots(2, 3, figsize=(12, 6))
for k, (name, im) in enumerate(variants):
    ax[0, k].imshow(im, cmap="gray", vmin=0, vmax=255)
    ax[0, k].set_title("%s  RMS=%.2f" % (name, rms(im)), fontsize=9); ax[0, k].axis("off")
    ax[1, k].hist(im.ravel(), bins=256, range=(0, 255))
    ax[1, k].set_xlabel("Intensity"); ax[1, k].set_ylabel("Pixel count")
plt.tight_layout(); plt.savefig(OUT + "/q1_5_contrast.png", dpi=150); plt.show()