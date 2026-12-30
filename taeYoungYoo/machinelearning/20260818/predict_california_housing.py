import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error

# 1. csv 파일 데이터 불러오기 및 데이터 프레임 변환
df = pd.read_csv('california_housing.csv')

print(f"데이터셋 크기: {df.shape}")
print(f'컬럼이름:\n {df.columns}')
print(df.head())

# 2. 주요 변수와 집값(PRICE) 간의 상관관계 시각화
# 캘리포니아 데이터의 주요 6개 변수를 선택하여 집값에 미치는 영향을 시각화
features = ['MedInc', 'HouseAge', 'AveRooms', 'AveBedrms', 'Population', 'AveOccup']

# 3 * 2 형태의 그래프 공간(Figure)을 만듭니다.
fig, axs = plt.subplots(figsize=(12, 8), ncols=3, nrows=2)

for i, feature in enumerate(features):
    row = int(i // 3)
    col = i % 3
    # seaborn의 regplot을 이용해 산점도와 선형회귀 직선을 함께 시각화
    sns.regplot(x=feature, y='PRICE', data=df, ax=axs[row][col], line_kws={'color': 'red', 'alpha': 0.5})


plt.tight_layout()
plt.show()



# 캘리포니아 주택 가격 회귀 모델 구현 예제
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error, root_mean_squared_error

# 1. csv 파일 데이터 불러오기 및 데이터프레임 변환
df = pd.read_csv('california_housing.csv')

# 2. 학습용 / 테스트용 데이터 분할 
# 예측을 위해 모델에 입력할 문제(X)와 정답(y)를 분리
y_target = df['PRICE']
X_features = df.drop(['PRICE'], axis=1)

# train_test_split을 사용하여 전체 데이터의 70%는 학습용으로, 30%는 평가용으로 나눔
X_train, X_test, y_train, y_test = train_test_split(X_features, y_target, test_size=0.3, random_state=156)

# 선형 회귀 모델 학습
lr = LinearRegression()

# fit()함수를 호출: 모델이 스스로 오차가 가장 적어지는 최적의 회귀계수를 학습
lr.fit(X_train, y_train)

# 테스트 데이터로 예측 및 성능 평가
y_preds = lr.predict(X_test)

# 평가 지표 계산 (MSE, RMSE, MAE, R^2)
mae = mean_absolute_error(y_test, y_preds)
mse = mean_squared_error(y_test, y_preds)
rmse = root_mean_squared_error(y_test, y_preds)
r2 = r2_score(y_test, y_preds)

print("\n[모델 평가 결과]")
print(f"MAE (평균 절대 오차)	:	{mae:.3f}")
print(f"MSE (평균 제곱 오차)	:	{mse:.3f}")
print(f"RMSE (평균 제곱근 오차):	{rmse:.3f}")
print(f"R^2	(결정 계수/설명력):	{r2:.3f}")
#	5.	회귀 계수(기울기)	및 절편 분석
print("\n[학습된 모델의 회귀식 파라미터]")
print(f"절편 (w0,	출발점):	{lr.intercept_:.3f}")
print(f"회귀 계수 (w1~wn,	각 변수의 영향력):	\n{np.round(lr.coef_,	1)}")
#	어떤 변수가 집값 예측에 가장 큰 영향을 미쳤는지 정렬
coeff =	pd.Series(data=np.round(lr.coef_,	1),	index=X_features.columns)
coeff_sorted =	coeff.sort_values(ascending=False)

print("\n[변수별 회귀 계수 (영향력 크기순 정렬)]")
print(coeff_sorted)






