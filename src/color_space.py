import os
import cv2
import matplotlib.pyplot as plt
from PIL.ImageOps import grayscale

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
img_path = os.path.join(base_dir, "resources", "img_4.png")

# read
# img = cv2.imread(img_path, cv2.COLOR_BGR2RGB)
# cv2.imshow('img', img)
# cv2.waitKey(0)
#
# plt.imshow(img)
# plt.show()

img = cv2.imread(img_path)
cv2.imshow('original', img)
converted_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
cv2.imshow('converted', converted_img)
grayscale_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow('grayscale', grayscale_img)
hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
cv2.imshow('hsv', hsv_img)

print(f"Original: {img.shape}")
print(f"RGB: {converted_img.shape}")
print(f"Gray: {grayscale_img.shape}")
print(f"HSV: {hsv_img.shape}")
cv2.waitKey(0)