from cv_helpers import *

SRC = os.path.join(DATA, "park_video.mp4")
NOISY = os.path.join(OUT, "noisy_video.mp4")
n = process_video(SRC, NOISY, lambda f: salt_pepper(f, density=0.05))
print("frames written:", n)

orig, noisy = get_frame(SRC, 0), get_frame(NOISY, 0)
print("noisy pixel ratio:", np.mean(np.any(orig != noisy, axis=2)))
show([orig, noisy], ["Original frame 0", "Noisy frame 0"], "q3_2_noise.png")