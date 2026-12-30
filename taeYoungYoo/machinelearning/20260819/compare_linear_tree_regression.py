import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor

df = pd.read_csv('california_housing.csv')
california_sample = df[['MedInc', 'PRICE']]

# DataFrame에서 랜덤하게 n=100개 만큼 추출
california_sample = california_sample.sample(n=100, random_state=0)

# 선형 회귀와 결정 트리 기반의 Regressor 생성. DecisionTreeRegressor의 max_depth는 각각 2, 7
lr_reg = LinearRegression()
rf_reg2 = DecisionTreeRegressor(max_depth=2)
rf_reg3 = DecisionTreeRegressor(max_depth=7)

# 실제 예측을 적용할 테스트용 데이터 셋을 2.0 ~ 10.0까지 100개 데이터셋 생성
X_test = np.arange(2.0, 10.0, 0.08).reshape(-1, 1)

# 캘리포니아 주택가격 데이터에서 시각화를 위해 피처는 MedInc만, 그리고 결정 데이터인 PRICE 추출
X_feature = california_sample['MedInc'].values.reshape(-1, 1)
y_target = california_sample['PRICE'].valeus.reshape(-1, 1)

# 학습과 예측 수행
lr_reg.fit(X_feature, y_target)
rf_reg2.fit(X_feature, y_target)
rf_reg3.fit(X_feature, y_target)

fig, (ax1, ax2, ax3) = plt.subplots(figsize=(14, 4), ncols=3)
# 선형 회귀로 학습된 모델 회귀 예측선
ax1.set_title('Linear Regression')
ax1.scatter(california_sample.MedInc, california_sample.PRICE, c='darkorange')
ax1.set_ylabel('PRICE')
ax1.plot(X_test, lr_reg, label='linear', linewidth=2)

ax2.set_title('Decision Tree Regression: maxdepth=2')
ax2.scatter(california_sample.MedInc, california_sample.PRICE, c='darkorange')
ax2.plot(X_test, rf_reg2, label='linear', linewidth=2)

ax3.set_title('Decision Tree Regression: maxdepth=7')
ax3.scatter(california_sample.MedInc, california_sample.PRICE, c='darkorange')
ax3.plot(X_test, rf_reg3, label='linear', linewidth=2)

plt.tight_layout()
plt.show()