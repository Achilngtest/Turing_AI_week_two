import numpy as np
import cv2

img = cv2.imread('image.png')
area = img.shape[0] * img.shape[1]
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
edged = cv2.Canny(blur, 50, 150)
contours, _ = cv2.findContours(edged, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)

for c in contours:
    if cv2.contourArea(c) < area * 0.25:
        continue

    approx = cv2.approxPolyDP(c, 0.02 * cv2.arcLength(c, True), True)
    if len(approx) == 4:
        card = approx
        break

pts = card.reshape(4, 2)

s = np.sum(pts, axis=1)
d = np.diff(pts, axis=1)

rect = np.array([
    pts[np.argmin(s)],
    pts[np.argmin(d)],
    pts[np.argmax(s)],
    pts[np.argmax(d)]
], dtype='float32'
)

(w, h) = (
    int(max(np.linalg.norm(rect[2]-rect[3]), np.linalg.norm(rect[1]-rect[0]))),
    int(max(np.linalg.norm(rect[1]-rect[2]), np.linalg.norm(rect[0]-rect[3])))
)

dst = np.array([[0,0],[w-1,0],[w-1,h-1],[0,h-1]], dtype='float32')
map = cv2.getPerspectiveTransform(rect, dst)
warp = cv2.warpPerspective(img, map, (w,h))

gray_warp = cv2.cvtColor(warp, cv2.COLOR_BGR2GRAY)
bw = cv2.adaptiveThreshold(gray_warp, 255,
                           cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                           cv2.THRESH_BINARY, 11, 7)

cv2.imshow('bw', bw)
cv2.waitKey(0)
cv2.imwrite("scanned_card.png", bw)