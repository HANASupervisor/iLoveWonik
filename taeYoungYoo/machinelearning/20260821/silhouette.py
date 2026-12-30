import pandas as pd
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, silhouette_samples # 실루엣 분석 평가 지표 API


iris = load_iris()
feature_names = ['sepal_width', 'sepal_length', 'petal_width', 'petal_length']
irisDF = pd.DataFrame(data=iris.data, columns=iris.feature_names)
kmeans = KMeans(n_clusters=3, init='k-means++', max_iter=300, random_state=0)
kmeans.fit(irisDF)
irisDF['cluster'] = kmeans.labels_
# iris의 모든 개별 데이터에 실루엣 개수 값 계산
score_samples = silhouette_samples(iris.data, irisDF['cluster'])
print(f'silhouette_samples() return값 shape:{score_samples.shape}')
# irisDF에 실루엣 계수 컬럼을 추가
irisDF['silhouette_coeff'] = score_samples
# 모든 데이터의 평균 실루엣 계수 값 계산
average_score = silhouette_score(iris.data, irisDF['cluster'])
print(f'붓꽃 데이터 세트 Silhouette Score:{average_score:.3f}')
# 각 그룹별 실루엣 계수 평균
print(irisDF.groupby('cluster')['silhouette_coeff'].mean())

# 각 군집 데이터별 Boxplot
import matplotlib.pyplot as plt
import seaborn as sns
import koreanize_matplotlib
plt.figure(figsize=(8, 6))
# x축은 군집(그룹) 번호, y축은 실루엣 계수
sns.boxplot(x='cluster', y='silhouette_coeff', data=irisDF, hue='cluster', palette='Set2')
plt.title('군집별 실루엣 계수 분포', fontsize=16)
plt.xlabel('군집 레이블')
plt.ylabel('실루엣 계수')
plt.show()

from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_samples, silhouette_score
import matplotlib.pyplot as plt
import matplotlib.cm as cm
from sklearn.datasets import load_iris
import numpy as np
from cluster_plot import visualize_cluster_plot
from silhouette import visualize_silhouette

iris=load_iris()
visualize_silhouette([1, 2, 3, 4,5 ], iris.data)