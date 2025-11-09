import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
import os

# 初始化工作目录
os.chdir(os.path.dirname(os.path.abspath(__file__)))

img = cv.imread('image.png')
h, w = img.shape[:2]

# 灰度
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
# Canny算子检测边缘
edges = cv.Canny(gray, 50, 150)
# 霍夫变换线检测
lines = cv.HoughLines(edges, 0.8, np.pi / 180, 150)

# print(lines)
# 多的维度删了
lines = lines[:, 0, :]
# print(lines)


def intersect(line1, line2) -> tuple | None:
    '''
    计算两条直线的交点  
    参数：
    - line1, line2: 两条直线，表示为(rho, theta)
    '''
    rho1, theta1 = line1
    rho2, theta2 = line2
    a1, b1 = np.cos(theta1), np.sin(theta1)
    a2, b2 = np.cos(theta2), np.sin(theta2)
    denom = a1 * b2 - a2 * b1
    if abs(denom) < 1e-10:
        return None
    x = (b2 * rho1 - b1 * rho2) / denom
    y = (a1 * rho2 - a2 * rho1) / denom
    return (int(round(x)), int(round(y)))


# 交点计算
points = []
for i in range(len(lines)):
    for j in range(i + 1, len(lines)):
        pt = intersect(lines[i], lines[j])
        # 平行的不要
        if pt is None:
            continue
        # 在图里的要
        x, y = pt
        if -w < x < 2 * w and -h < y < 2 * h:
            points.append(pt)

# 排序（跟后面四个变换关键点对应上）
points = sorted(points, key=lambda x: (x[0], x[1]))
print(points)
print([0, h], [0, 0], [w, h], [w, 0])
# 转为np数组
pts_src = np.float32(points)

# 透视变换
M = cv.getPerspectiveTransform(
    pts_src, np.float32([[0, h], [0, 0], [w, 0], [w, h]]))
temp = cv.warpPerspective(img, M, (w, h))

# 二值化（高对比度指的是这个吧）
gray = cv.cvtColor(temp, cv.COLOR_BGR2GRAY)
_, img = cv.threshold(gray, 165, 255, cv.THRESH_BINARY)

cv.imshow('ans', img)
cv.waitKey(0)

cv.imwrite('ans.png', img)
