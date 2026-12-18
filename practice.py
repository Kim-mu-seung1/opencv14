import cv2

original = cv2.imread("img/ganadi.png", cv2.IMREAD_GRAYSCALE)

cv2.imshow("Original",original)


ret = cv2.waitKey(0)
print(ret)
cv2.destroyAllWindows()

# enter = 13