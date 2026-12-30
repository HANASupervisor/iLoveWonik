import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

bike_df = pd.read_csv('./bike_train.csv')
print(bike_df.shape)
print(bike_df.head())
print(bike_df.info())

# datetime컬럼의 데이터 타입 변경
bike_df['datetime'] = bike_df['datetime'].apply(pd.to_datetime)

# datetime 타입에서 년, 월, 일, 시간 추출
bike_df['year'] = bike_df['datetime'].apply(lambda x: x.year)
bike_df['month'] = bike_df['datetime'].apply(lambda x: x.month)
bike_df['day'] = bike_df['datetime'].apply(lambda x: x.day)
bike_df['hour'] = bike_df['datetime'].apply(lambda x: x.hour)
print(bike_df.head(3))

# 불필요한 컬럼 삭제 casual + registered = count
drop_columns = ['datetime', 'casual', 'registered']
bike_df = bike_df.drop(drop_columns, axis=1)

# 각 컬럼 vs ['count'] 컬럼 값을 시각화: barplot()
# cat_features에 있는 모든 칼럼별로 개별 칼럼값에 따른 count의 합을 barplot으로 시각화
fig, axs = plt.subplots(figsize=(16, 8), ncols=4, nrows=2)
cat_features = ['year', 'month', 'season', 'weather', 'day', 'hour', 'holiday', 'workingday']

for i, feature in enumerate(cat_features):
    row = int(i//4)
    col = i % 4
    # seaborn의 barplot을 이용해 칼럼 값에 따른 count합을 표현
    sns.barplot(x=feature, y='count', data=bike_df, hue=feature, ax=axs[row][col])

plt.tight_layout()
plt.show()


## RMSLE함수 구현
from sklearn.metrics import mean_squared_error, mean_absolute_error, root_mean_squared_error

# log값 변환 시 NAN등의 이슈로 log()가 아닌 log1p() 사용해서 RMSLE 계산
# log1p(x) => log(x+1)
def rmsle(y_true, y_pred):
    log_y = np.log1p(y_true)
    log_pred = np.log1p(y_pred) # log(1+x), x=0인 경우 log(1)=0
    squared_error = (log_y - log_pred) ** 2
    rmsle = np.sqrt(np.mean(squared_error))
    return rmsle

# Evaluate Regression함수
def evaluate_regr(y_true, y_pred):
    rmsle_val = rmsle(y_true, y_pred)
    rmse_val = root_mean_squared_error(y_true, y_pred)
    mae_val = mean_absolute_error(y_true, y_pred)
    print(f"RMSLE: {rmsle_val}, RMSE: {rmse_val}, MAE: {mae_val}")


# LinearRegression을 이용해 회귀 예측
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.linear_model import LinearRegression, Ridge, Lasso

y_target = bike_df['count']
X_features = bike_df.drop('count', axis=1)

X_train, X_test, y_train, y_test = train_test_split(X_features, y_target, test_size=0.3, random_state=0)

lr_reg = LinearRegression()
lr_reg.fit(X_train, y_train)
pred = lr_reg.predict(X_test)

evaluate_regr(y_test, pred)

# 자전거 대여 수요 예측 오차 값이 가장 큰 데이터 확인
def get_top_error_data(y_test, pred, n_tops=5):
    # 실제 대여 횟수(count)와 예측값을 서로 비교
    result_df = pd.DataFrame(y_test.values, columns=['real_count'])
    result_df['pred_count'] = np.round(pred)
    result_df['diff'] = np.abs(result_df['real_count'] - result_df['pred_count'])

    # 예측값과 실제 값이 가장 큰 데이터 순으로 출력
    print(result_df.sort_values('diff', ascending=False)[:n_tops])

get_top_error_data(y_test, pred, n_tops=5)
y_target.hist()
plt.show()


# 데이터 세트 분포 확인
y_log_transform = np.log1p(y_target)
y_log_transform.hist()
plt.show()


# target 데이터 로그 변환
# 타겟 칼럼인 count 값을 log1p()로 로그 변환
y_target_log = np.log1p(y_target)

# 로그 변환된 y_target_log를 반영해 학습/테스트 세트 분할
X_train, X_test, y_train, y_test = train_test_split(X_features, y_target_log, test_size=0.3, random_state=0)

# 
lr_reg = LinearRegression()
lr_reg.fit(X_train, y_train)
pred = lr_reg.predict(X_test)

# 테스트 데이터의 target값을 원래 스케일로 변환: expml() 사용
y_test_exp = np.expm1(y_test)

pred_exp = np.expm1(pred)

print('log 변환 후 성능 측정')
evaluate_regr(y_test_exp, pred_exp)

import pandas as pd

# 개별 피쳐들의 회귀 계수값 시각화
coef = pd.Series(lr_reg.coef_, index=X_features.columns)
coef_sort = coef.sort_values(ascending=False)

plt.figure()
sns.barplot(x=coef_sort.values, y=coef_sort.index)
plt.savefig('5.9-bike_hist_coef.png')
plt.close()


# 원핫인코딩 이용해서 자전거 대여 수요 예측
X_features_ohe = pd.get_dummies(X_features, columns=['year', 'month', 'day', 'hour', 'holiday',
                                                    'workingday', 'season', 'weather'])


X_train, X_test, y_train, y_test = train_test_split(X_features_ohe, y_target_log, test_size=0.3, random_state=0)

# 모델과 학습/테스트 데이터 세트를 입력하면 성능 평가 수치를 반환
def get_model_prediction(model, X_train, X_test, y_train, y_test, isexpm1=False):
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    if isexpm1:
        y_test = np.expm1(y_test)
        pred = np.expm1(pred)
    print(f"### {model.__class__.__name__} ###")
    evaluate_regr(y_test, pred)

# 모델별로 평가 수행
lr_reg = LinearRegression()
ridge_reg = Ridge(alpha=10)
lasso_reg = Lasso(alpha=0.01)
for model in [lr_reg, ridge_reg, lasso_reg]:
    get_model_prediction(model, X_train, X_test, y_train, y_test, isexpm1=True)


coef = pd.Series(lr_reg.coef_, index=X_features_ohe.columns)
coef_sort = coef.sort_values(ascending=False)[:20]
plt.figure()
sns.barplot(x=coef_sort.values, y=coef_sort.index)
plt.tight_layout()
plt.savefig('5.9-bike_ohe_hist_coef.png')
plt.close()


from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from xgboost import XGBRegressor
from lightgbm import LGBMRegressor
print('### 회귀 트리를 이용한 회귀 예측 ###')
# 랜덤 포레스트, GBM, XGBoost, LightGBM model 별로 평가 수행
rf_reg = RandomForestRegressor(n_estimators=500)
gbm_reg = GradientBoostingRegressor(n_estimators=500)
xgb_reg = XGBRegressor(n_estimators=500)
lgbm_reg = LGBMRegressor(n_estimators=500, verbose=0)
for model in [rf_reg, gbm_reg, lgbm_reg]:
    get_model_prediction(model, X_train, X_test, y_train, y_test, isexpm1=True)