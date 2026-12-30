from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import numpy as np
from sklearn.metrics import mean_squared_error, r2_score

# 데이터 준비
X_data = np.random.rand(100, 1) # 균등분포에서 100개 데이터 랜덤 추출
y_target = 3 * X_data + 2 +np.random.randn(100, 1)* 0.5
X_train, X_test, y_train, y_test = train_test_split(X_data, y_target, test_size=0.2)

# 2. 객체 생성 및 모델 학습
model = LinearRegression()
model.fit(X_train, y_train)

# 모델 예측
y_pred = model.predict(X_test)

# 4. 성능 평가
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f'mse: {mse}, r*2: {r2}')

# 계수 해석
print(f'회귀 계수(coef_): {model.coef_}, 절편: {model.intercept_}')



# predict california housing price
import pandas as pd
from sklearn.datasets import fetch_california_housing

# 1. 캘리포니아 데이터셋 불러오기
california = fetch_california_housing()

# 2. 판다스 데이터 프레임으로 변환
df = pd.DataFrame(california.data, columns=california.feature_names)
df['PRICE'] = california.target

print(california.feature_names)
print(california.target)

# 3. CSV 파일로 저장(인덱스 제외)
file_name = 'california_housing.csv'
df.to_csv(file_name, index=False)
print(f'{file_name} saved')