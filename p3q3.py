from cv_helpers import *

NOISY = os.path.join(OUT, "noisy_video.mp4")
F1 = os.path.join(OUT, "filtered_video_1.mp4")
KSIZE = 3                                  # odd window size
n = process_video(NOISY, F1, lambda f: cv2.medianBlur(f, KSIZE))
print("frames written:", n)