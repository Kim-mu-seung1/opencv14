import cv2
import numpy as np
from basic.blur import size

#original = np.zeros((300, 500, 3), dtype = np.uint8)

def onChange(value):
    global size
    size = value

# cv2.namedWindow("Trackbar")
cv2.createTrackbar("brush_size", "Trackbar", 50, 100, onChange)
# #트랙바 이름 : brush_size, 창 이름 : Trackbar, 기본값 : 50, 최대값 : 100
# cv2.waitKey(0)
# cv2.destroyAllWindows()

if __name__ == "__main__":
    pass