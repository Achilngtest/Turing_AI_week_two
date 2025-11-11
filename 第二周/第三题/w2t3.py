import cv2
import numpy as np

background = cv2.imread('image.png')
silder = cv2.imread('silder.png')
slider = cv2.imread('slider.png')

gray_bg = cv2.cvtColor(background, cv2.COLOR_BGR2GRAY)
gray_slider = cv2.cvtColor(slider, cv2.COLOR_BGR2GRAY)

res = cv2.matchTemplate(gray_bg, gray_slider, cv2.TM_CCOEFF)
min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
top_left = max_loc
h, w, _ = silder.shape
bottom_right = (top_left[0] + w, top_left[1] + h)
print(bottom_right)

result = background.copy()
result[top_left[1]:bottom_right[1], top_left[0]:bottom_right[0]] = silder

cv2.imwrite("merged_result.png", result)
cv2.waitKey(0)