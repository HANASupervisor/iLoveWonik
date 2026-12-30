import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

# Bundle형태의 데이터를 데이터 프레임 형태로 정리하기
cancer_df = load_breast_cancer()
# print(cancer_df.data)
# print(cancer_df.feature_names)
# print(cancer_df.target)
# print(cancer_df.target_names)
cancer = pd.DataFrame(cancer_df.data, columns=cancer_df.feature_names)
# cancer['target'] = cancer_df.target

# 데이터 정리 끝났으니까 데이터 크기 확인해보기
print('### Step 1: 데이터 로딩 ###')
print(f'원본 데이터 형태(shape): {cancer.shape}')
print()

# 데이터 스케일링
print('### Step 2: StandardScaler 스케일링 ###')
std_scaler = StandardScaler()
cancer_scaled = std_scaler.fit_transform(cancer)
print()
# print(cancer_scaled)

# PCA 사용해서 차원 축소
print('### Step 3: PCA를 통한 차원 축소 (30차원 -> 2차원) ###')
pca = PCA(n_components=2)
cancer_pca = pca.fit_transform(cancer_scaled)
print(f'PCA 변환 후 데이터 형태(shape): {cancer_pca.shape}')


# feature_importance확인하기
print('### Step 4: 정보 보존율(변동성 비율 확인) ###')
print(f'PCA Component별 정보 보존율: {pca.explained_variance_ratio_}')

print('2개의 축이 보존하는 총 정보량:', np.round(np.sum(pca.explained_variance_ratio_), 2))

### Step 5. 2차원 평면에 시각화 하기 ###
print('### Step 5: 2차원 평면에 시각화하기 ###')
pca_columns = ['PCA Component 1', 'PCA Component 2']
pca_df = pd.DataFrame(cancer_pca, columns=pca_columns)
cancer_pca_df = pca_df
cancer_pca_df['target'] = cancer_df.target
# print(cancer_pca_df)

markers = ['^', 'o']

for i, marker in enumerate(markers):
    x_axis_value = cancer_pca_df[cancer_pca_df['target'] == i]['PCA Component 1']
    y_axis_value = cancer_pca_df[cancer_pca_df['target'] == i]['PCA Component 2']

    plt.scatter(x_axis_value, y_axis_value, marker=marker, c=['red','green'][i])
    plt.savefig('hw07-pca_result.png')

plt.show()

print('hw07-pca_result.png 파일 저장 완료')

# randomforest와 성능 비교
rfc = RandomForestClassifier(random_state=156)
rfc_score = cross_val_score(rfc, cancer_scaled, cancer_df.target, scoring='accuracy', cv=3)
pca_score = cross_val_score(rfc, cancer_pca, cancer_df.target, scoring='accuracy', cv=3)



print(f'원본 데이터(30차원) 평균 정확도: {np.round(np.mean(rfc_score), 4)}')
print(f'PCA 데이터(2차원) 평균 정확도: {np.round(np.mean(pca_score), 4)}')