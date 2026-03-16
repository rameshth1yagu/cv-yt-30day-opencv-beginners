# This script demonstrates basic image input/output operations in OpenCV.
# It reads an image from a file, writes it to a new file, and displays it in a window.

import cv2
import os

# --- 1. Setup paths ---
# Get the base directory of the project
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --- 2. Read an image ---
# cv2.imread() reads an image from the specified file and returns it as a NumPy array.
# The second argument is a flag that specifies the way the image should be read.
# The default is cv2.IMREAD_COLOR, which loads a color image.
img_path = os.path.join(base_dir, "resources", "img_1.png")
img = cv2.imread(img_path)
# Print the shape of the image (height, width, channels)
print(img.shape)

# --- 3. Write an image ---
# cv2.imwrite() saves an image to a specified file.
# The first argument is the file path, and the second is the image to be saved.
output_path = os.path.join(base_dir, "resources", "img_1_out.png")
cv2.imwrite(output_path, img)

# --- 4. Visualize the image ---
# cv2.imshow() displays an image in a window.
# The first argument is the window name, and the second is the image to be displayed.
cv2.imshow('image_frame1', img)
# cv2.waitKey(0) waits for a key press. This is important to keep the image window open.
cv2.waitKey(0)