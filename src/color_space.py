# This script demonstrates how to convert an image from one color space to another using OpenCV.
# It reads an image, converts it to RGB, Grayscale, and HSV color spaces, and displays them.

import os
import cv2
import matplotlib.pyplot as plt
from PIL.ImageOps import grayscale

# --- 1. Setup paths and read the image ---
# Get the base directory of the project
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Construct the full path to the image
img_path = os.path.join(base_dir, "resources", "img_4.png")

# --- 2. Reading image with different libraries (commented out) ---
# The following lines show how to read an image with OpenCV and display it with Matplotlib.
# Note that OpenCV reads images in BGR format by default, while Matplotlib expects RGB.
# img = cv2.imread(img_path, cv2.COLOR_BGR2RGB)
# cv2.imshow('img', img)
# cv2.waitKey(0)
#
# plt.imshow(img)
# plt.show()

# --- 3. Read image and convert to different color spaces ---
# Read the image using OpenCV in the default BGR format
img = cv2.imread(img_path)
# Display the original image
cv2.imshow('original', img)

# Convert the image from BGR to RGB
converted_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# Display the RGB image
cv2.imshow('converted', converted_img)

# Convert the image from BGR to Grayscale
grayscale_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# Display the Grayscale image
cv2.imshow('grayscale', grayscale_img)

# Convert the image from BGR to HSV
hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# Display the HSV image
cv2.imshow('hsv', hsv_img)

# --- 4. Print the shape of the images ---
# The shape of the image is a tuple of (height, width, channels).
# Grayscale images have only one channel.
print(f"Original: {img.shape}")
print(f"RGB: {converted_img.shape}")
print(f"Gray: {grayscale_img.shape}")
print(f"HSV: {hsv_img.shape}")

# --- 5. Wait for a key press to exit ---
# This is important to keep the image windows open until the user presses a key.
cv2.waitKey(0)