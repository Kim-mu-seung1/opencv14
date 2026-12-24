import cv2
import numpy as np
# numpy를 np로 재정의

def openCanvas(canvas):
    #canvas = np.zeros((150, 150, 3), dtype = np.uint8) * 255 # 크기 150x150, 자료형 = np.uint8, 전체 요소에다가 255를 곱함
    # 255를 곱한게 요소를 늘리는게 아니라 모든 요소 값에 255를 곱하라는 뜻임.
    # 150x150크기의 모든 픽셀에 255를 곱함
    # np.ones()는 모든 픽셀들의 초기값을 전부 1로 하는것
    # np.zeros()는 모든 픽셀들의 초기값을 전부 0으로 하는것
    
    cv2.rectangle(canvas, (50, 50), (100, 100), (0, 0, 255), 2)
    cv2.imshow("Canvas",canvas)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
if __name__ == "__main__": # 단독으로 테스트해보기 위해 쓴거임(단일테스트)
    openCanvas(np.zeros((150,150,3), dtype = np.uint8)) # python draw.py로 입력해서 테스트해봄
    
