import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from lightgbm import LGBMRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeRegressor
from xgboost import XGBRegressor

def get_model_cv_prediction(model, X_data, y_target):
    neg_rmse_scores = cross_val_score(model, X_data, y_target, scoring='neg_root_mean_squared_error', cv=5)
    rmse_scores = -1 * neg_rmse_scores
    avg_rmse = np.mean(rmse_scores)

    print(f'{model.__class__.__name__} 5교차 검증 평균 RMSE: {avg_rmse:.3f}')

df = pd.read_csv('california_housing.csv')
y_target = df['PRICE']
X_data = df.drop(['PRICE'], axis=1, inplace=False)

dt_reg = DecisionTreeRegressor(random_state=0, max_depth=4)
rf_reg = RandomForestRegressor(random_state=0, n_estimators=100)
gb_reg = GradientBoostingRegressor(random_state=0, n_estimators=100)
xgb_reg = XGBRegressor(random_state=0, n_estimators=100)
lgb_reg = LGBMRegressor(random_state=0, n_estimators=100, verbose=0)

models = [dt_reg, rf_reg, gb_reg, xgb_reg, lgb_reg]
for model in models:
    get_model_cv_prediction(model, X_data, y_target)

# california housing price predict
# RandomForoestRegressor 모델을 이용한 시각화: feature_importance_ 속성 사용
rf_reg = RandomForestRegressor(n_estimators=100, random_state=0)
rf_reg.fit(X_data, y_target)

feature_series = pd.Series(data=rf_reg.feature_importances_, index=X_data.columns)
feature_series = feature_series.sort_values(ascending=False)

sns.barplot(x=feature_series, y=feature_series.index)
plt.title('Feature Importance')
plt.ylabel('Features')
plt.xlabel('Importance')
plt.tight_layout()
plt.show()

