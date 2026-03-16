# This script demonstrates how to apply binary thresholding to an image using OpenCV.
# It also shows the effect of blurring before and after thresholding.

import cv2
import os

# --- 1. Setup paths and read the image ---
# Get the base directory of the project
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Construct the full path to the image
img_path = os.path.join(base_dir, "resources", "img_9.png")


# --- 2. Read and preprocess the image ---
# Read the image using OpenCV in the default BGR format
img = cv2.imread(img_path)
cv2.imshow('img', img)
# Convert the image from BGR to Grayscale
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow('img_gray', img_gray)

# --- 3. Apply binary thresholding ---
# cv2.threshold(src, thresh, maxval, type)
# - src: The source grayscale image.
# - thresh: The threshold value.
# - maxval: The maximum value to be used with the THRESH_BINARY and THRESH_BINARY_INV thresholding types.
# - type: The thresholding type.
#   - cv2.THRESH_BINARY: If pixel value > thresh, it is set to maxval, else it is set to 0.
ret, thresh = cv2.threshold(img_gray, 70, 255, cv2.THRESH_BINARY)
cv2.imshow('thresh', thresh)

# --- 4. Blur the thresholded image ---
# Blurring can help to remove noise from the thresholded image.
blur_thresh = cv2.blur(thresh, (10,10))
cv2.imshow('blur_thresh', blur_thresh)

# --- 5. Apply thresholding again ---
# Applying thresholding again on the blurred image can result in a cleaner segmentation.
ret, thresh = cv2.threshold(blur_thresh, 70, 255, cv2.THRESH_BINARY)
cv2.imshow('thresh_again', thresh)

# --- 6. Wait for a key press to exit ---
cv2.waitKey(0)