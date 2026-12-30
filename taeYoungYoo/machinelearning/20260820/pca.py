from sklearn.datasets import load_iris
import pandas as pd
import matplotlib.pyplot as plt

iris = load_iris()
columns = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
irisDF = pd.DataFrame(iris.data, columns=columns)
irisDF['target'] = iris.target

# setosa는 세모 versicolor는 네모, virginica는 동그라미로 표현
markers = ['^', 's', 'o']

# setosa의 target값은 0, versicolor는 1, virginica는 2, 각 target별로 다른 shape로 scatter plot찍음
for i, marker in enumerate(markers):
    x_axis_data = irisDF[irisDF['target']==i]['sepal_length']
    y_axis_data = irisDF[irisDF['target']==i]['sepal_width']
    plt.scatter(x_axis_data, y_axis_data, marker=marker, label=iris.target_names[i])

plt.legend()
plt.xlabel('sepal length')
plt.ylabel('sepal width')
plt.show()

from sklearn.datasets import load_iris
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

iris = load_iris()

columns = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
irisDF = pd.DataFrame(iris.data, columns=columns)
irisDF['target'] = iris.target
print(f'원본 데이터 shape: {irisDF.shape}')

# Target값을 제외한 모든 속성 값을 StandardScaler를 이용해 표준 정규 분포로 변환
iris_scaled = StandardScaler().fit_transform(irisDF.iloc[:, :-1])
print(f'PCA 적용 전 shape: {iris_scaled.shape}')



# n_components=2: PCA로 변환할 차원의 수
pca = PCA(n_components=2)

# pca.fit(iris_scaled) # 공분산 행렬 생성, 주성분 분석
# iris_pca = pca.transform(iris_scaled) #  차원 축소된 새로운 데이터 생성
iris_pca = pca.fit_transform(iris_scaled)
print(f'PCA 적용 후 shape:{iris_pca.shape}')

# PCA로 변환된 데이터의 컬럼 명을 각각 pca_component_1, pca_component_2로 설정
pca_columns = ['pca_component_1', 'pca_component_2']
irisDF_pca = pd.DataFrame(iris_pca, columns=pca_columns)
irisDF_pca['target'] = iris.target
print(irisDF_pca.head(3))

#차원 축소된 데이터 세트를 시각화
print(f'주성분 기여도: {pca.explained_variance_ratio_}')

# setosa를 세모, versicolor를 네모, virginica를 동그라미로 표시
markers = ['^', 's', 'o']

# pca_component_1을 x축, pc_component_2를 y축으로 scatter plot 수행
for i, marker in enumerate(markers):
    x_axis_data = irisDF_pca[irisDF_pca['target']==i]['pca_component_1']
    y_axis_data = irisDF_pca[irisDF_pca['target']==i]['pca_component_2']
    plt.scatter(x_axis_data, y_axis_data, marker=marker, label=iris.target_names[i])

plt.legend()
plt.xlabel('pca_component_1')
plt.ylabel('pca_component_2')
plt.show()


print(pca.explained_variance_ratio_)


# 원본 데이터에 RandomForestClassifier와 교차검증을 이용하여 정확도 결과 비교
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
import numpy as np

rcf = RandomForestClassifier(random_state=156)
scores = cross_val_score(rcf, iris.data, iris.target, scoring='accuracy', cv=3)
print('원본 데이터 교차 검증 개별 정확도:', scores)
print('원본 데이터 평균 정확도:', np.mean(scores))
print('-' * 50)


# 2차원 PCA로 변환한 데이터 세트에 RandomForestClassifier 적용
pca_X = irisDF_pca[['pca_component_1', 'pca_component_2']]
scores_pca = cross_val_score(rcf, pca_X, iris.target, scoring='accuracy', cv=3)
print('PCA 변환 데이터 교차 검증 개별 정확도:', scores_pca)
print('PCA 변환 데이터 평균 정확도:', np.mean(scores_pca))