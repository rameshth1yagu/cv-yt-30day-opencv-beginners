# This script demonstrates how to find and draw contours in an image using OpenCV.
# Contours are the boundaries of objects in an image.

import cv2
import os

# --- 1. Setup paths and read the image ---
# Get the base directory of the project
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Construct the full path to the image
img_path = os.path.join(base_dir, "resources", "img_13.png")

# --- 2. Read and preprocess the image ---
# Read the image using OpenCV in the default BGR format
img = cv2.imread(img_path)
# Convert the image from BGR to Grayscale
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# Apply binary thresholding to the grayscale image.
# Pixels with intensity > 127 are set to 0 (black), and pixels with intensity <= 127 are set to 255 (white).
ret, thresh = cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY_INV)

# --- 3. Find contours ---
# cv2.findContours(image, mode, method)
# - image: The source binary image.
# - mode: The contour retrieval mode.
#   - cv2.RETR_TREE: Retrieves all of the contours and reconstructs a full hierarchy of nested contours.
# - method: The contour approximation method.
#   - cv2.CHAIN_APPROX_SIMPLE: Compresses horizontal, vertical, and diagonal segments and leaves only their end points.
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

# --- 4. Draw contours and bounding boxes ---
# Iterate over the found contours.
for cnt in contours:
    # Filter out small contours based on their area.
    if cv2.contourArea(cnt) > 200:
        # The following line would draw the contour itself.
        #cv2.drawContours(img, cnt, -1,(0,255,0), 10)

        # Get the bounding box of the contour.
        x1, y1, w, h = cv2.boundingRect(cnt)
        # Draw a rectangle around the contour.
        cv2.rectangle(img, (x1,y1), (x1+w,y1+h), (0,255,0), 2)

# --- 5. Display the images ---
cv2.imshow('img', img)
cv2.imshow('thresh', thresh)

# --- 6. Wait for a key press to exit ---
cv2.waitKey(0)