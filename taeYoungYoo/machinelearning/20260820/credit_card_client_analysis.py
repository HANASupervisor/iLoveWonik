import pandas as pd
from tabulate import tabulate

df = pd.read_excel('default of credit card clients.xls', header=1, sheet_name='Data').iloc[0:, 1:]
print(df.shape)
print(tabulate(df.head(3), headers='keys', tablefmt='psql'))

df =df.rename(columns={'PAY_0': 'PAY_1', 'default payment next month': 'default'})

y_target=df['default']
X_features = df.drop('default', axis=1)


import seaborn as sns
import matplotlib.pyplot as plt

corr = X_features.corr()
plt.figure(figsize=(14, 14))
sns.heatmap(corr, annot=True, fmt='.1f')
plt.savefig('./credit_card_heatmap.png')
plt.close()


from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
# BILL_AMT1 ~ BILL_AMT6까지 속성명 생성
cols_bill = ['BILL_AMT' + str(i) for i in range(1, 7)]
print('대상 속성명:', cols_bill)

scaler = StandardScaler()
df_cols_scaled = scaler.fit_transform(X_features[cols_bill])

# 2개의 PCA 속성을 가진 PCA 객체 생성
pca = PCA(n_components=2)
# fit() 호출: explained_variance_ratio_ 계산
pca.fit(df_cols_scaled)
print('PCA Component별 정보 보존율: ', pca.explained_variance_ratio_)


import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

rcf = RandomForestClassifier(n_estimators=300, random_state=156)
scores = cross_val_score(rcf, X_features, y_target, scoring='accuracy', cv=3)

print('CV=3 개별 fold별 정확도: ', scores)
print(f'평균 정확도: {np.mean(scores):.4f}')

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# 원본 데이터 세트에 StandardScaler 적용
scaler = StandardScaler()
df_scaled = scaler.fit_transform(X_features)

# 6개 컴포넌트를 가진 PCA 변환 수행 후
# cross_val_score로 분류 예측
pca = PCA(n_components=6)
df_pca = pca.fit_transform(df_scaled)
scores_pca = cross_val_score(rcf, df_pca, y_target, scoring='accuracy', cv=3)

print(f'CV=3 PCA 변환된 개별 FOLD 세트 별 정확도: {scores_pca}')
print(f'PCA 변환 데이터 셋 평균 정확도: {np.mean(scores_pca):.4f}')