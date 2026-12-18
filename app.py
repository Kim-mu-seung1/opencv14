import sys
import cv2
import numpy as np

file_name = "img/shape.png"

def main() :
    original = cv2.imread(file_name)
    if original is None :
        print("이미지 불러오기 실패")
        return
    
    # 1. 그레이 스케일 변환
    gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)

    # 2. 노이즈 제거(Blur)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # 3. 이진화
    _, binary = cv2.threshold(blur, 240, 255, cv2.THRESH_BINARY_INV)
    
    # 4. 윤곽선 검출
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # 5. 윤곽선 복사
    result = original.copy()

    #------------------------------------------------------------------------
    # contour : 점 위치 리스트 (y, x)
    
    for contour in contours:
        epsilon = 0.02 * cv2.arcLength(contour, True) # arcLength : 시작점과 끝점의 곡선길이
        approx = cv2.approxPolyDP(contour, epsilon, True)
        vertices = len(approx)
        print(vertices)
        
        # 원 제외 윤곽선 그리기
        if vertices == 8:
            continue
        cv2.drawContours(result, [contour], -1, (0, 255, 0), 3) # 윤곽선 그려줌    
        
        for point in approx:
            x = point[0][0]
            y = point[0][1]
            cv2.circle(result, (x,y), 8, (255, 0, 255), -1) # 점찍기(마지막 매개변수가 -이면 속을 채우는 원을 그림)
            
    # 6. 결과 출력
    cv2.imshow("Result", result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__" :
    if len(sys.argv) > 1 :
        file_name = sys.argv[1]
        
    main()
    
    
    