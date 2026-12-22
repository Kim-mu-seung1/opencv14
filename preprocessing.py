import pandas as pd
# 전처리 과정
df = pd.read_csv("dataset/train.csv")
print(df.info()) # 요약해서 나옴  (어떤 자료형인지 등)

df = df.convert_dtypes() # 타입 반환
print(df.info())
# 결측치 : 값이 다 있는게 아닌거 ( Age, Cabin, Embarked)
# string : 범주형, 수치형 : 숫자형

# 결측치 처리
# 숫자형 데이터의 결측치는 중앙값으로 대체
df['Age'] = df['Age'].fillna(df['Age'].median()) # 비어있는 값을 이제 내가 전달하는 값으로 채워

# 최빈값 : 빈도가 높은 값(제일 많은 값)
# 2. 범주형 데이터의 결측치는 최빈값으로 대체
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

# 결측치가 너무 많은 경우 삭제 (Cabin은 삭제)
df = df.drop(columns=['Cabin'])

print(df.info())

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

df = df[selected_columns] # 변수 줄이기
df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

df.info() # print안해도 알아서 출력됨
print(df.head(10))
df.to_csv("dataset/titanic_preprocessed.csv") # 전처리한 csv 저장


