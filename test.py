import pandas as pd

df = pd.read_csv("dataset/student.csv")

methods = [] # 메소드
attributes = [] # 속성

for name in dir(df):
    if name.startswith("_"):
        continue
    
    try:
        attr = getattr(df, name)
        
    except Exception as e:
        continue
    
    if callable(attr): # callable이면 함수라는 뜻
        methods.append(name) # 객체의 함수들이 담겨져있음
    else:
        attributes.append(name) # 객체의 변수들이 담겨져있음
        
    # 라이브러리 안에 어떤 함수, 변수들이 있는지 확인할 수 있음
    
