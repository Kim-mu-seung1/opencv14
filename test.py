def test_match(point:tuple) -> str:
    
    ret = ""

    match point: # 튜플을 받아서 패턴 매칭
        case(0,0):
            ret = "원점 입니다."
        case(0,y):
            ret = f"x축 위의 점 y={y}"
        case(x,0):
            ret = f"y축 위의 점 x = {x}"
        case(x,y):
            ret = f"원점도, 축위에 있지도 않은 좌표 ({x},{y})"
        case _:
            raise ValueError("좌표가 아닙니다.")
        
    return ret


