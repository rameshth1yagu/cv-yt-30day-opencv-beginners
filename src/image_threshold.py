import cv2
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
img_path = os.path.join(base_dir, "resources", "img_9.png")


img = cv2.imread(img_path)
cv2.imshow('img', img)
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow('img_gray', img_gray)
ret, thresh = cv2.threshold(img_gray, 70, 255, cv2.THRESH_BINARY)
cv2.imshow('thresh', thresh)
blur_thresh = cv2.blur(thresh, (10,10))
cv2.imshow('blur_thresh', blur_thresh)
ret, thresh = cv2.threshold(blur_thresh, 70, 255, cv2.THRESH_BINARY)

cv2.imshow('thresh_again', thresh)
cv2.waitKey(0)