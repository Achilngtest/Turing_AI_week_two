import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np
import os

# 初始化工作目录
os.chdir(os.path.dirname(os.path.abspath(__file__)))

img = plt.imread('image.png')
# print(img.shape)

# matplotlib默认RGB读的，OpenCV默认是BGR，那我直接用OpenCV保存matplotlib读的图

# 转换u8
img = (img * 255).astype(np.uint8)

cv.imwrite('out.png', img)
