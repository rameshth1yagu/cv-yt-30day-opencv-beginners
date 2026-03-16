import cv2
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# read image
img = cv2.imread(os.path.join(base_dir, "resources", "img_1.png"))
print(img.shape)

# write image
cv2.imwrite(os.path.join(base_dir, "resources", "img_1_out.png"), img)

# Visualize image
cv2.imshow('image_frame1', img)
cv2.waitKey(0)