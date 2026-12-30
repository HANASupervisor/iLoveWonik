import pandas as pd
import numpy as np
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import Lasso, ElasticNet, Ridge
from sklearn.model_selection import cross_val_score

# # alpha값에 따른 회귀 모델의 폴드 평균 RMSE를 출력하고 회귀 계수값들을 DataFrame으로 반환
# alpha값에 따른 회귀 모델의 폴드 평균 RMSE를 출력하고
# 회귀 계수값들을 DataFrame으로 반환
def get_linear_reg_eval(model_name, params=None, X_data_n=None, y_target_n=None):
    coeff_df = pd.DataFrame()

    print('#######', model_name, '#######')

    for param in params:
        if model_name == 'Ridge':
            model = Ridge(alpha=param)

        elif model_name == 'Lasso':
            model = Lasso(alpha=param)

        elif model_name == 'ElasticNet':
            model = ElasticNet(alpha=param, l1_ratio=0.7)

        neg_rmse_scores = cross_val_score(
            model,
            X_data_n,
            y_target_n,
            scoring="neg_root_mean_squared_error",
            cv=5
        )

        avg_rmse = np.mean(-1 * neg_rmse_scores)

        print(
            f"alpha: {param}일 때 5 폴드 세트의 평균 RMSE: "
            f"{avg_rmse:.3f}"
        )

        # cross_val_score는 evaluation metric만 반환하므로
        # 모델을 다시 학습하여 회귀 계수 추출
        model.fit(X_data_n, y_target_n)

        coeff = pd.Series(
            data=model.coef_,
            index=X_data_n.columns
        )

        colname = 'alpha:' + str(param)
        coeff_df[colname] = coeff

    return coeff_df