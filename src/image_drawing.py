import cv2
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
img_path = os.path.join(base_dir, "resources", "img_12.png")

img = cv2.imread(img_path)

# line
cv2.line(img, (100,50), (400,50), (0, 255, 255), 3)

# rectangle
cv2.rectangle(img, (100,100), (400,200), (0, 0, 0), 5)

# circle
cv2.circle(img, (300,350), 100, (255, 0, 0), -1)

# text
cv2.putText(img, 'Hello CV', (500, 200), cv2.FONT_ITALIC, 2, (255, 0, 100), 5)
cv2.imshow('img', img)
cv2.waitKey(0)