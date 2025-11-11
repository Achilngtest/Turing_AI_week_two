import cv2
import numpy as np

img = cv2.imread('image.png')
image = img.copy()
image[:, :, [0, 2]] = img[:, :, [2, 0]]

cv2.imshow('image1', img)
cv2.imshow('image2', image)
cv2.waitKey(0)
cv2.destroyAllWindows()