# This script demonstrates how to read and display a video file using OpenCV.
# It also shows how to get video properties like FPS, resolution, and duration.

import cv2
import os

# --- 1. Setup paths ---
# Get the base directory of the project
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Construct the full path to the video file
video_path = os.path.join(base_dir, "resources", "day_traffic.mov")

# --- 2. Read the video and get its properties ---
# cv2.VideoCapture() creates a video capture object.
# It can be used to read from a video file or a camera.
vdo = cv2.VideoCapture(video_path)

# Get video properties using vdo.get()
fps = vdo.get(cv2.CAP_PROP_FPS)  # Frames per second
width = vdo.get(cv2.CAP_PROP_FRAME_WIDTH)
height = vdo.get(cv2.CAP_PROP_FRAME_HEIGHT)
total_frames = vdo.get(cv2.CAP_PROP_FRAME_COUNT)
duration = total_frames / fps  # in seconds

# Print the video properties
print(f"FPS: {fps}")
print(f"Resolution: {int(width)}x{int(height)}")
print(f"Total frames: {int(total_frames)}")
print(f"Duration: {duration:.2f}s")

# --- 3. Visualize the video ---
# The while loop reads the video frame by frame.
ret = True
while ret:
    # vdo.read() returns a boolean (ret) indicating if a frame was read successfully,
    # and the frame itself.
    ret, frame = vdo.read()

    # If a frame was read successfully, display it.
    if ret:
        cv2.imshow('vdo_frame', frame)
        # cv2.waitKey() waits for a specified time in milliseconds.
        # We use 1000 / fps to get the correct delay between frames.
        cv2.waitKey(int(1000 / fps))

# --- 4. Clean up ---
# Release the video capture object.
vdo.release()
# Close all OpenCV windows.
cv2.destroyAllWindows()