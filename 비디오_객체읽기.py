import cv2
import sys
import numpy as np

filename = "video/shapes_movement.mp4"
winname = "Moving Objects"

def getHSV(event, x, y, flags, userdata) :
    if event == cv2.EVENT_LBUTTONDOWN :
        h, s, v = userdata[y][x]
        print(f"h : {h}, s : {s}, v : {v}")
        
def main() :
    cap = cv2.VideoCapture(filename)

    if not cap.isOpened() :
        print("동영상을 열 수 없습니다.")
        exit()
        
    # 직전 프레임의 객체들의 중심좌표 리스트
    prev_centers = []
    cv2.namedWindow(winname)
    
    ret, frame = cap.read()
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    cv2.setMouseCallback(winname, getHSV, hsv)
    
    while True :
        # 프레임 한 장 읽어오기
        ret, frame = cap.read()
        
        if not ret :
            break        
        
        hsv[:] = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        lower_blue = np.array([100, 100, 100])
        upper_blue = np.array([110, 255, 255])
        
        blue = cv2.inRange(hsv, lower_blue, upper_blue)
        contours, _ = cv2.findContours(blue, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE) 
                
        current_objects = []
        for contour in contours :
            x, y, w, h = cv2.boundingRect(contour)
            cx = x + w // 2
            cy = y + h // 2

            current_objects.append((x, y, w, h, cx, cy))
        
        for x, y, w, h, cx, cy in current_objects :
            is_right_moving = False
            for pcx, pcy in prev_centers:
                distance = abs(cx - pcx) + abs(cy - pcy)
                if distance < 80 :
                    #if cx > pcx :
                    is_right_moving = True
                    break
                
            if is_right_moving :
                cv2.rectangle(frame, (x,y), (x+w, y+h), (0, 0, 255), 2)
                cv2.putText(frame, "Blue", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,0,255), 2 )
                
        prev_centers = [(cx, cy) for _,_,_,_, cx, cy in current_objects]
        
        cv2.imshow(winname, blue)
        # ms 1/1000 초 
        # 30FPS  
        if cv2.waitKey(0) == 27 :
            break
        
        
    cap.release()
    cv2.destroyAllWindows()
    
if __name__ == "__main__" :
    if len(sys.argv) > 1 :
        try :
            filename = int(sys.argv[1])
        except ValueError:
            print("실행인자는 숫자가 아님")
            filename = sys.argv[1]
        '''
        if sys.argv[1].isdigit() :
            # 0, 1, 2 숫자 입력
            filename = int(sys.argv[1])
        else :
            # video/test.mp4
            filename = sys.argv[1]
        '''
    main()