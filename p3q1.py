from cv_helpers import *

path = os.path.join(DATA, "park_video.mp4")
cap = cv2.VideoCapture(path)
if not cap.isOpened():
    raise FileNotFoundError("Cannot open video: " + os.path.abspath(path))
n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
fps = cap.get(cv2.CAP_PROP_FPS)
w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
print("Frames:", n, "| FPS:", fps, "| Size:", w, "x", h, "| Duration: %.2f s" % (n / fps))
cap.release()
show([get_frame(path, n // 2)], ["Middle frame"], "q3_1_frame.png")