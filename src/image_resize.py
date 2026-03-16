import cv2
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
img_path = os.path.join(base_dir, "resources", "img_2.png")

# read image
img = cv2.imread(img_path)
print(f"Image shape: {img.shape}")
cv2.imshow('frame_img', img)
#cv2.waitKey(0)

# resize
resized_img = cv2.resize(img, (550, 450))
print(f"Image shape after resize: {resized_img.shape}")

# visualize
cv2.imshow('frame_img_resize', resized_img)
cv2.waitKey(0)