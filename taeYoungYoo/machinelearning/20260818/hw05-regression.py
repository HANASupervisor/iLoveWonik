import seaborn as sns
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.model_selection import cross_val_score
from sklearn.metrics import root_mean_squared_error, r2_score



diamonds = sns.load_dataset('diamonds')
# print(diamonds.head())
# print(diamonds.info())

# target은 price임
# 1. 숫자형 피쳐만 추출
num_features = ['carat', 'depth', 'table', 'x', 'y', 'z']
X = diamonds.loc[:,num_features]

print(X) # 숫자형 피처만 추출

fig, ax = plt.subplots(figsize=(14,8), ncols=3, nrows=1)



# 원본 타깃 분포 히스토그램
sns.histplot(
    data=diamonds,
    x='price',
    bins=30,
    stat='count',          # y축을 Count로 유지
    kde=True,              # 밀도 곡선 추가
    edgecolor='black',
    color='purple',
    ax=ax[0]
)
ax[0].set_title('Original Price Distribution\n Right-Skewed')

sns.histplot(
    x=np.log1p(diamonds['price']),
    bins=30,
    stat='count',
    kde=True,
    edgecolor='black',
    color='green',
    ax=ax[1]
)
ax[1].set_title('Log Transformed Price Distribution\n (Normal-like)')

sns.regplot(
    data=diamonds,
    x='carat',
    y='price',
    scatter_kws={'alpha': 0.5},
    line_kws={'alpha': 0.5 ,'color': 'red'}   
    )
ax[2].set_ylim(0, 20000)
ax[2].set_xlabel('carat')
ax[2].set_ylabel('price')
ax[2].set_title('Carat vs Price (All Sample)')

plt.show()



# Step 3:  기본 선형 회귀 모델 평가(pipeline 활용)
lr_pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('lr', LinearRegression())
])

# y값 로그 씌워서 변경
y = np.log1p(diamonds.loc[:,'price'])

# 학습 
model =lr_pipeline.fit(X, y)

# 예측
y_pred = model.predict(X)

rmse = root_mean_squared_error(y, y_pred)
r2 = r2_score(y, y_pred)


# Step 4: Ridge, Lasso 모델 다항 회귀 및 규제 모델 성능 평가(Pipeline 사용 권장)
# linear_regression (Polynomial Degree: 2)
pipeline = Pipeline([
    ('polynomial', PolynomialFeatures(degree=2, include_bias=False)),
    ('standardscaler', StandardScaler()),
    ('linearregression', LinearRegression())
])

neg_root_mean_squared_scores = cross_val_score(pipeline, X, y, cv=5, scoring='neg_root_mean_squared_error')
poly_root_mean_squared_scores = neg_root_mean_squared_scores * -1
avg_rmse = np.mean(poly_root_mean_squared_scores)
print(f'-> 5 폴드 평균 RMSE: {np.round(avg_rmse, 4)}')


# Ridge 모델
ridge_alphas = [0.01, 0.1, 1, 10, 100]

ridge_scores = []
for ridge_alpha in ridge_alphas:
    ridge_pipeline = Pipeline([
        ('polynomial', PolynomialFeatures(degree=2, include_bias=False)),
        ('standardscaler', StandardScaler()),
        ('ridge', Ridge(alpha=ridge_alpha))
    ])

    neg_root_mean_quared_scores = cross_val_score(ridge_pipeline, X, y, cv=5, scoring='neg_root_mean_squared_error')
    root_mean_squared_scores = neg_root_mean_quared_scores * -1
    avg_rmse = np.mean(root_mean_squared_scores)
    ridge_scores.append(avg_rmse)

# rmse가 가장 작은 ridgescore값선택
print(f'가장 작은 ridge회귀를 가능케하는 alpha값: {ridge_alphas[np.argmin(ridge_scores)]}')


lasso_alphas = [0.001, 0.005, 0.01, 0.1, 1]

lasso_scores = []
for lasso_alpha in lasso_alphas:
    lasso_pipeline = Pipeline([
        ('polynomial', PolynomialFeatures(degree=2, include_bias=False)),
        ('standardscaler', StandardScaler()),
        ('lasso', Lasso(alpha=lasso_alpha))
    ])

    neg_root_mean_quared_scores = cross_val_score(lasso_pipeline, X, y, cv=5, scoring='neg_root_mean_squared_error')
    lasso_root_mean_squared_scores = neg_root_mean_quared_scores * -1
    lasso_avg_rmse = np.mean(lasso_root_mean_squared_scores)
    lasso_scores.append(lasso_avg_rmse)

print(f'가장 작은 lasso회귀를 가능케하는 alpha값: {lasso_alphas[np.argmin(lasso_scores)]}')

