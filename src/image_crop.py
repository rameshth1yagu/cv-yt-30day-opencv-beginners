# This script demonstrates how to crop a region of interest (ROI) from an image using NumPy slicing.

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

# --- 3. Crop the image ---
# OpenCV images are NumPy arrays. We can use array slicing to crop a region of interest.
# The format is [y_start:y_end, x_start:x_end].
cropped_img = img[150:650, 250:500]
print(f"cropped_img shape: {cropped_img.shape}")

# --- 4. Display the original and cropped images ---
cv2.imshow("frame_img", img)
cv2.imshow("cropped_img", cropped_img)

# --- 5. Wait for a key press to exit ---
cv2.waitKey(0)