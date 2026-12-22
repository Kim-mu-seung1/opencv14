import pandas as pd
# 전처리 과정
df = pd.read_csv("dataset/GaltonFamilies.csv")
print(df.info()) # 요약해서 나옴  (어떤 자료형인지 등)

# dataframe에서 사용하는 type으로 자동 변환
df = df.convert_dtypes() # 타입 반환

# 훈련에 사용할 컬럼 선택
selected_columns = ["father", "mother", "gender", "childHeight"]


# 파생변수는 만들지 않음. 
df = df[selected_columns]
df.info()

# 가공된 데이터프레임을 csv로 저장
df.to_csv("dataset/Galton_preprocessed.csv") # 저장



"""
print(df.info())

# 이상치 제거
print(df['Age'].describe())
Q1 = df['Age'].quantile(0.25) # 전체 데이터의 25%자리의 값
Q3 = df['Age'].quantile(0.75) # 전체 데이터의 75%자리의 값

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

df = df[(df['Age'] >= lower) & (df['Age'] <= upper)]
print(df['Age'].describe())

# 훈련에 사용할 컬럼 선택
selected_columns = ['Survived','Pclass','Sex','Age',
                     'SibSp','Parch','Fare','Embarked']

# 파생변수 추가
df = df[selected_columns] # 변수 줄이기
df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

df.info() # print안해도 알아서 출력됨
print(df.head(10))
df.to_csv("dataset/titanic_preprocessed.csv") # 전처리한 csv 저장
"""

