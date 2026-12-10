from cv_helpers import *

NOISY = os.path.join(OUT, "noisy_video.mp4")       # NOT filtered_video_1
F2 = os.path.join(OUT, "filtered_video_2.mp4")
n = process_video(NOISY, F2, lambda f: cv2.GaussianBlur(f, (5, 5), 1.2))
print("frames written:", n)

# quantitative check on one frame vs the original video
orig = get_frame(os.path.join(DATA, "park_video.mp4"), 10)
f1 = get_frame(os.path.join(OUT, "filtered_video_1.mp4"), 10)
f2 = get_frame(F2, 10)
print("PSNR median  :", psnr(orig, f1))
print("PSNR gaussian:", psnr(orig, f2))