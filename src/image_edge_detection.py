import os
import cv2
import numpy as np

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
img_path = os.path.join(base_dir, "resources", "img_11.png")

img = cv2.imread(img_path)
cv2.imshow('img', img)

edge_img = cv2.Canny(img, 200, 300)
cv2.imshow('edge_img', edge_img)

edge_img_d = cv2.dilate(edge_img, np.ones((5, 5), dtype=np.int8))
cv2.imshow('dilate', edge_img_d)

edge_img_e = cv2.erode(edge_img_d, np.ones((5, 5), dtype=np.int8))
cv2.imshow('erode', edge_img_e)
cv2.waitKey(0)