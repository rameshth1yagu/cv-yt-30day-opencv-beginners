import cv2
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
video_path = os.path.join(base_dir, "resources", "day_traffic.mov")

# read video
vdo = cv2.VideoCapture(video_path)
fps = vdo.get(cv2.CAP_PROP_FPS) #get video's frames per second
width  = vdo.get(cv2.CAP_PROP_FRAME_WIDTH)
height = vdo.get(cv2.CAP_PROP_FRAME_HEIGHT)
total_frames = vdo.get(cv2.CAP_PROP_FRAME_COUNT)
duration = total_frames / fps  # in seconds

print(f"FPS: {fps}")
print(f"Resolution: {int(width)}x{int(height)}")
print(f"Total frames: {int(total_frames)}")
print(f"Duration: {duration:.2f}s")

# visualize video
ret = True
while ret:
    ret, frame = vdo.read()
    if ret:
        cv2.imshow('vdo_frame', frame)
        cv2.waitKey(int(1000 / fps))

# clean up
vdo.release()
cv2.destroyAllWindows()