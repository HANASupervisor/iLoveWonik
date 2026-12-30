import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline
import seaborn as sns

# 1. 데이터 불러오기
california = fetch_california_housing()
X_data = pd.DataFrame(california.data, columns=california.feature_names)

# X_data = X_data[["MedInc", "HouseAge", 'AveRooms', 'AveBedrms', 'AveOccup']]
y_target = california.target

print(X_data.head())

# 2. 릿지 회귀: alpha(벌점 강도) 값에 따른 변화 관찰하기
alphas = [0, 100, 1000, 10000]

print('[교차 검증(Cross Validation)을 이용한 릿지 회귀 모델 평가]\n')

for alpha in alphas:
    # 4. 파이프라인 생성(데이터 정규화 + 릿지 모델 학습): 데이터 누수 방지
    pipeline = Pipeline(

        [
            {'scaler', StandardScaler()},
            ('ridge', Ridge(alpha=alpha))
        ]
    )

    # 5. 교차 검증 수행 (cv=5 수행): neg_root_mean_squared_error를 사용하여 RMSE를 계산
    neg_rmse_scores = cross_val_score(pipeline, X_data, y_target,
                                      scoring='neg_root_mean_squared_error', cv=5)

    # 6. 결과 출력(마이너스를 다시 양수로 변환)
    rmse_scores = -1 * neg_rmse_scores
    avg_rmse = np.mean(rmse_scores)

    print(f'규제 강도(Alpha)가 {alpha}일 때')
    print(f" - 5 folds 개별 RMSE: {np.round(rmse_scores, 3)}")
    print(f' - 최종 평균 RMSE: {avg_rmse:.3f}\n')


coeff_df = pd.DataFrame() # 각  alpha에 따른 회귀 계수 값을 저장하는 DataFrame 생성

fig, axs = plt.subplots(figsize=(14, 6), nrows=1, ncols=len(alphas), sharey=True)
for pos, alpha in enumerate(alphas):
	ridge =	Ridge(alpha=alpha)
	ridge.fit(X_data,	y_target)
	#	alpha에 따른 피처별로 회귀 계수를 Series로 변환하고 이를 DataFrame의 컬럼으로 추가
	coeff =	pd.Series(data=ridge.coef_,	index=X_data.columns)
	colname =	'alpha:'+str(alpha)
	coeff_df[colname]	=	coeff
	#	막대 그래프로 각 alpha 값에서의 회귀 계수를 시각화,	회귀 계수값이 높은 순으로 표현
	coeff =	coeff.sort_values(ascending=False)
	axs[pos].set_title(colname)
	axs[pos].set_xlim(-1.5,	1.5)
	sns.barplot(x=coeff.values,	y=coeff.index,	ax=axs[pos])


plt.tight_layout()
plt.show()
sort_column =	'alpha:' +	str(alphas[0])
coeff_df.sort_values(by=sort_column,	ascending=False,	inplace=True)
print(coeff_df)