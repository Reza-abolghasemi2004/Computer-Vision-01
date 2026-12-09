import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

DATA, OUT = r"C:\Users\Reza\Desktop\Computer-Vision-01\data", r"outputs"          # configurable paths
os.makedirs(OUT, exist_ok=True)

def load(name, flags=cv2.IMREAD_COLOR):
    p = os.path.join(DATA, name)
    if not os.path.exists(p):
        raise FileNotFoundError("File not found: " + os.path.abspath(p))
    im = cv2.imread(p, flags)
    if im is None:
        raise ValueError("OpenCV could not decode: " + p)
    return im

def to_u8(a):
    return np.clip(np.rint(a), 0, 255).astype(np.uint8)

def show(imgs, titles, name):
    fig, ax = plt.subplots(1, len(imgs), figsize=(4 * len(imgs), 4))
    for a, im, t in zip(np.atleast_1d(ax), imgs, titles):
        if im.ndim == 3:
            a.imshow(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
        else:
            a.imshow(im, cmap="gray", vmin=0, vmax=255)
        a.set_title(t, fontsize=9); a.axis("off")
    plt.tight_layout(); plt.savefig(os.path.join(OUT, name), dpi=150); plt.show()

def rms(g):
    g = g.astype(np.float64)
    return float(np.sqrt(np.mean((g - g.mean()) ** 2)))

def psnr(a, b):
    mse = np.mean((a.astype(np.float64) - b.astype(np.float64)) ** 2)
    return float("inf") if mse == 0 else 10 * np.log10(255.0 ** 2 / mse)

# ---------- noise ----------
def salt_pepper(img, density, seed=None):
    rng = np.random.default_rng(seed)
    out = img.copy()
    r = rng.random(img.shape[:2])               # one random number per pixel
    out[r < density / 2] = 0                    # pepper
    out[(r >= density / 2) & (r < density)] = 255   # salt
    return out

def gaussian_noise(img, mean=0.0, sigma=25.0, seed=None):
    rng = np.random.default_rng(seed)
    noisy = img.astype(np.float64) + rng.normal(mean, sigma, img.shape)
    return to_u8(noisy)

# ---------- manual filtering (NumPy only) ----------
def filter2d(img, k, flip=False, mode="reflect"):
    """Spatial filtering. flip=False: cross-correlation, flip=True: true convolution."""
    k = np.asarray(k, dtype=np.float64)
    if flip:
        k = k[::-1, ::-1]
    kh, kw = k.shape
    if kh % 2 == 0 or kw % 2 == 0:
        raise ValueError("Kernel dimensions must be odd")
    if img.ndim == 3:
        return np.dstack([filter2d(img[..., c], k, False, mode) for c in range(img.shape[2])])
    ph, pw = kh // 2, kw // 2
    p = np.pad(img.astype(np.float64), ((ph, ph), (pw, pw)), mode=mode)
    H, W = img.shape
    out = np.zeros((H, W))
    for i in range(kh):
        for j in range(kw):
            out += k[i, j] * p[i:i + H, j:j + W]    # shifted copy x weight
    return out

def gauss_kernel(size=5, sigma=1.0):
    a = np.arange(size) - size // 2
    x, y = np.meshgrid(a, a)
    g = np.exp(-(x ** 2 + y ** 2) / (2 * sigma ** 2))
    return g / g.sum()                          # normalize: sum = 1

def median_filter(img, size=3):
    if img.ndim == 3:
        return np.dstack([median_filter(img[..., c], size) for c in range(img.shape[2])])
    r = size // 2
    p = np.pad(img, r, mode="reflect")
    H, W = img.shape
    stack = np.stack([p[i:i + H, j:j + W] for i in range(size) for j in range(size)])
    return np.median(stack, axis=0).astype(np.uint8)   # median of each window

SX = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
SY = SX.T
LAP = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]])

# ---------- video ----------
def process_video(src, dst, fn):
    cap = cv2.VideoCapture(src)
    if not cap.isOpened():
        raise FileNotFoundError("Cannot open video: " + src)
    fps = cap.get(cv2.CAP_PROP_FPS)
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    wr = cv2.VideoWriter(dst, cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))
    if not wr.isOpened():
        raise RuntimeError("VideoWriter could not open: " + dst)
    n = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        wr.write(fn(f)); n += 1
    cap.release(); wr.release()
    return n

def get_frame(path, idx):
    cap = cv2.VideoCapture(path)
    for i in (idx, idx - 1, idx - 2):           # last frame sometimes fails to decode
        cap.set(cv2.CAP_PROP_POS_FRAMES, max(i, 0))
        ok, f = cap.read()
        if ok:
            cap.release(); return f
    cap.release(); raise RuntimeError("Cannot read frame near %d" % idx)