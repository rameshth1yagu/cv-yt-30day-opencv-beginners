# This script demonstrates edge detection using the Canny edge detector in OpenCV.
# It also shows how to use dilation and erosion to modify the detected edges.

import os
import cv2
import numpy as np

# --- 1. Setup paths and read the image ---
# Get the base directory of the project
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Construct the full path to the image
img_path = os.path.join(base_dir, "resources", "img_11.png")

# --- 2. Read the image ---
# Read the image using OpenCV in the default BGR format
img = cv2.imread(img_path)
cv2.imshow('img', img)

# --- 3. Perform Canny edge detection ---
# cv2.Canny(image, threshold1, threshold2)
# - threshold1: The lower threshold for the hysteresis procedure.
# - threshold2: The upper threshold for the hysteresis procedure.
edge_img = cv2.Canny(img, 200, 300)
cv2.imshow('edge_img', edge_img)

# --- 4. Dilate the edges ---
# Dilation increases the thickness of the edges.
# It uses a kernel (in this case, a 5x5 matrix of ones) to convolve with the image.
edge_img_d = cv2.dilate(edge_img, np.ones((5, 5), dtype=np.int8))
cv2.imshow('dilate', edge_img_d)

# --- 5. Erode the edges ---
# Erosion thins the edges.
# It is the opposite of dilation.
edge_img_e = cv2.erode(edge_img_d, np.ones((5, 5), dtype=np.int8))
cv2.imshow('erode', edge_img_e)

# --- 6. Wait for a key press to exit ---
cv2.waitKey(0)