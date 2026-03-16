# This script demonstrates how to draw various shapes (line, rectangle, circle) and text on an image using OpenCV.

import cv2
import os

# --- 1. Setup paths and read the image ---
# Get the base directory of the project
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Construct the full path to the image
img_path = os.path.join(base_dir, "resources", "img_12.png")

# --- 2. Read the image ---
# Read the image using OpenCV in the default BGR format
img = cv2.imread(img_path)

# --- 3. Draw shapes and text on the image ---

# a) Draw a line
# cv2.line(image, start_point, end_point, color, thickness)
# - color: in BGR format
# - thickness: in pixels
cv2.line(img, (100,50), (400,50), (0, 255, 255), 3)

# b) Draw a rectangle
# cv2.rectangle(image, start_point, end_point, color, thickness)
cv2.rectangle(img, (100,100), (400,200), (0, 0, 0), 5)

# c) Draw a circle
# cv2.circle(image, center, radius, color, thickness)
# - thickness: -1 fills the circle
cv2.circle(img, (300,350), 100, (255, 0, 0), -1)

# d) Put text on the image
# cv2.putText(image, text, org, fontFace, fontScale, color, thickness)
# - org: The bottom-left corner of the text string
cv2.putText(img, 'Hello CV', (500, 200), cv2.FONT_ITALIC, 2, (255, 0, 100), 5)

# --- 4. Display the modified image ---
cv2.imshow('img', img)

# --- 5. Wait for a key press to exit ---
cv2.waitKey(0)