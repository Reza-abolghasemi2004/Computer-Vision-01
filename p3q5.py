from cv_helpers import *

paths = {"Original": os.path.join(DATA, "park_video.mp4"),
         "Noisy": os.path.join(OUT, "noisy_video.mp4"),
         "Filtered 1": os.path.join(OUT, "filtered_video_1.mp4"),
         "Filtered 2": os.path.join(OUT, "filtered_video_2.mp4")}
cap = cv2.VideoCapture(paths["Original"])
n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); cap.release()
idx = {"first": 0, "middle": n // 2, "last": n - 1}

fig, ax = plt.subplots(3, 4, figsize=(16, 9))
for r, (lab, i) in enumerate(idx.items()):
    for c, (name, p) in enumerate(paths.items()):
        ax[r, c].imshow(cv2.cvtColor(get_frame(p, i), cv2.COLOR_BGR2RGB))
        ax[r, c].set_title("%s - %s frame" % (name, lab), fontsize=8); ax[r, c].axis("off")
plt.tight_layout(); plt.savefig(OUT + "/q3_5_compare.png", dpi=150); plt.show()

for name, p in paths.items():
    cap = cv2.VideoCapture(p)
    print("%-10s FPS=%.2f size=%dx%d frames=%d" % (name, cap.get(cv2.CAP_PROP_FPS),
          cap.get(cv2.CAP_PROP_FRAME_WIDTH), cap.get(cv2.CAP_PROP_FRAME_HEIGHT),
          cap.get(cv2.CAP_PROP_FRAME_COUNT)))
    cap.release()