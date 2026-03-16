# This script demonstrates different blurring techniques available in OpenCV.
# Blurring is often used to reduce noise in an image.

import cv2
import os

# --- 1. Setup paths and read the image ---
# Get the base directory of the project
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Construct the full path to the image
img_path = os.path.join(base_dir, "resources", "noise_cow.png")

# --- 2. Read the image ---
# Read the image using OpenCV in the default BGR format
img = cv2.imread(img_path)
print(f"Image shape: {img.shape}")

# --- 3. Apply different blurring techniques ---
# Define the kernel size for blurring. A larger kernel size means more blur.
k_size = 7

# a) Averaging Blur
# This is the simplest type of blurring. It takes the average of all the pixels under the kernel area.
blur_img = cv2.blur(img, (k_size, k_size))

# b) Gaussian Blur
# This is similar to the averaging blur, but it uses a Gaussian kernel.
# It gives more weight to the pixels in the center of the kernel.
gblur_img = cv2.GaussianBlur(img, (k_size, k_size), 3)

# c) Median Blur
# This takes the median of all the pixels under the kernel area.
# It is very effective in removing salt-and-pepper noise.
median_blur_img = cv2.medianBlur(img, k_size)

# --- 4. Display the original and blurred images ---
cv2.imshow('frame', img)
cv2.imshow('blur_frame', blur_img)
cv2.imshow('gblur_img', gblur_img)
cv2.imshow('median_blur_img', median_blur_img)

# --- 5. Wait for a key press to exit ---
cv2.waitKey(0)