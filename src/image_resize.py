# This script demonstrates how to resize an image to a specific width and height using OpenCV.

import cv2
import os

# --- 1. Setup paths and read the image ---
# Get the base directory of the project
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Construct the full path to the image
img_path = os.path.join(base_dir, "resources", "img_2.png")

# --- 2. Read the image ---
# Read the image using OpenCV in the default BGR format
img = cv2.imread(img_path)
print(f"Image shape: {img.shape}")
cv2.imshow('frame_img', img)
#cv2.waitKey(0) # This line is commented out to allow the script to continue execution.

# --- 3. Resize the image ---
# cv2.resize(src, dsize)
# - src: The source image.
# - dsize: The desired size for the output image (width, height).
resized_img = cv2.resize(img, (550, 450))
print(f"Image shape after resize: {resized_img.shape}")

# --- 4. Visualize the resized image ---
cv2.imshow('frame_img_resize', resized_img)

# --- 5. Wait for a key press to exit ---
cv2.waitKey(0)