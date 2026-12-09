from cv_helpers import *

img = load("Peppers.png")

def on_v(bgr, fn):
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    hsv[..., 2] = fn(hsv[..., 2])
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

def stretch(v):
    lo, hi = float(v.min()), float(v.max())
    return to_u8((v - lo) / (hi - lo + 1e-9) * 255)

dark = on_v(img, lambda v: to_u8(v * 0.35))
equal = on_v(dark, cv2.equalizeHist)
stret = on_v(dark, stretch)
for n, im in [("dark", dark), ("equalized", equal), ("stretched", stret)]:
    cv2.imwrite(OUT + "/" + n + ".png", im)         # reused in Q7
show([img, dark, equal, stret], ["Original", "Dark", "Equalized (V)", "Stretched (V)"], "q1_6_enhance.png")

fig, ax = plt.subplots(1, 4, figsize=(16, 3))
for a, (n, im) in zip(ax, [("Original", img), ("Dark", dark), ("Equalized", equal), ("Stretched", stret)]):
    a.hist(cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[..., 2].ravel(), bins=256, range=(0, 255))
    a.set_title("V histogram: " + n); a.set_xlabel("V"); a.set_ylabel("Count")
plt.tight_layout(); plt.savefig(OUT + "/q1_6_hist.png", dpi=150); plt.show()