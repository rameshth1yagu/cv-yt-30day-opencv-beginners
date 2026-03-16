import cv2
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
img_path = os.path.join(base_dir, "resources", "noise_cow.png")

img = cv2.imread(img_path)
print(f"Image shape: {img.shape}")

k_size = 7
blur_img = cv2.blur(img, (k_size, k_size))
gblur_img = cv2.GaussianBlur(img, (k_size, k_size), 3)
median_blur_img = cv2.medianBlur(img, k_size)

cv2.imshow('frame', img)
cv2.imshow('blur_frame', blur_img)
cv2.imshow('gblur_img', gblur_img)
cv2.imshow('median_blur_img', median_blur_img)
cv2.waitKey(0)