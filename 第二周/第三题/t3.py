import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
import os

# 初始化工作目录
os.chdir(os.path.dirname(os.path.abspath(__file__)))

img = cv.imread('image.png')
silder = cv.imread('silder.png')

# 灰度
img_gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# 二值化
_, img_BINARY = cv.threshold(img_gray, 100, 255, cv.THRESH_BINARY)

# 查找轮廓
contours, _ = cv.findContours(
    255 - img_BINARY, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

# 找到最大轮廓
largest = max(contours, key=cv.contourArea)

# 边界参数
x, y, w, h = cv.boundingRect(largest)
cx, cy = int(x + w / 2), int(y + h / 2)


def QAQ(OvO: int = 1) -> None:
    '''
    看看找的准不准
    '''
    if OvO == 1:
        O_o = img.copy()
        cv.rectangle(O_o, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv.circle(O_o, (cx, cy), 5, (255, 0, 0), -1)
        cv.imshow('Result', O_o)
        cv.waitKey(0)
        return
    return


# 看看找的准不准
QAQ(1)

# 获取尺寸
h_s, w_s = silder.shape[:2]

# 计算左上角坐标（中心对齐）
x0 = int(cx - w_s / 2)
y0 = int(cy - h_s / 2)

# 直接拼接
ans = img.copy()
ans[y0:y0 + h_s, x0:x0 + w_s] = silder

cv.imshow('Final Result', ans)
cv.waitKey(0)

cv.imwrite('ans.png', ans)
