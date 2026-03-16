# This script demonstrates how to apply adaptive thresholding to an image using OpenCV.
# Adaptive thresholding is useful when the lighting conditions are not uniform across the image.

import cv2
import os

# --- 1. Setup paths and read the image ---
# Get the base directory of the project
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Construct the full path to the image
img_path = os.path.join(base_dir, "resources", "img_10.png")

# --- 2. Read and convert the image to grayscale ---
# Read the image using OpenCV in the default BGR format
img = cv2.imread(img_path)
# Convert the image from BGR to Grayscale
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# --- 3. Apply adaptive thresholding ---
# cv2.adaptiveThreshold(src, maxValue, adaptiveMethod, thresholdType, blockSize, C)
# - src: The source grayscale image.
# - maxValue: The maximum value to be used with the THRESH_BINARY and THRESH_BINARY_INV thresholding types.
# - adaptiveMethod: The adaptive thresholding algorithm to use.
#   - cv2.ADAPTIVE_THRESH_GAUSSIAN_C: The threshold value is a weighted sum of neighborhood values where weights are a Gaussian window.
# - thresholdType: The thresholding type (e.g., cv2.THRESH_BINARY).
# - blockSize: The size of a pixel neighborhood that is used to calculate a threshold value for the pixel.
# - C: A constant subtracted from the mean or weighted mean.
thresh = cv2.adaptiveThreshold(img_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 21,30)

# --- 4. Display the original and thresholded images ---
cv2.imshow('img', img)
cv2.imshow('adaptive', thresh)

# --- 5. Wait for a key press to exit ---
cv2.waitKey(0)
