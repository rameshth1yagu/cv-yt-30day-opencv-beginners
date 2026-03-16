import cv2
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
img_path = os.path.join(base_dir, "resources", "img_2.png")

img = cv2.imread(img_path)
print(f"Image shape: {img.shape}")
cropped_img = img[150:650, 250:500]
print(f"cropped_img shape: {cropped_img.shape}")

cv2.imshow("frame_img", img)
cv2.imshow("cropped_img", cropped_img)
cv2.waitKey(0)