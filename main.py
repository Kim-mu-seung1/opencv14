import matplotlib.pyplot as plt # 그래프로 시각적으로 보기 위함
from sklearn.linear_model import LinearRegression
import numpy as np

father_height = [165, 168, 170, 172, 175, 178, 180]
child_height = [170, 185, 174, 176, 178, 181, 183]

X = np.array(father_height).reshape(-1, 1)
y = np.array(child_height) # 정답지

model = LinearRegression()
model.fit(X, y)

#전처리할게 없어서 파이프라인 안만듬

pred = model.predict([[165]]) # 아빠키가 174일때 자녀 키 예측
print("아빠 키가 174일때, 자녀 키 예측 결과 : ", pred)
X_line = np.linspace(min(father_height), max(father_height), 100).reshape(-1, 1)
y_line = model.predict(X_line)

plt.scatter(father_height, child_height, label = "Data")
plt.plot(X_line, y_line, label="Linear Regression")

plt.xlabel("Father Height (cm)")
plt.ylabel("Child Height (cm)")
plt.title("Simple Linear Regression Example")
plt.legend()

plt.show()