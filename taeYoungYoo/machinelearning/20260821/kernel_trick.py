# kde커널 함수 탐색 반경
import numpy as np
from sklearn.datasets import make_blobs
from sklearn.cluster import MeanShift
from sklearn.cluster import estimate_bandwidth

X, y = make_blobs(n_samples=200, n_features=2, centers=3, cluster_std=0.7, random_state=0)

# bandwidth=0.8로 설정
meanshift = MeanShift(bandwidth=0.8)
cluster_labels = meanshift.fit_predict(X)
print(f'cluster labels 유형: {np.unique(cluster_labels)}')

# bandwidth = 1.0 으로 설정
meanshift = MeanShift(bandwidth=1.0)
cluster_labels = meanshift.fit_predict(X)
print(f'bandwidth=1.0, cluster labels 유형: {np.unique(cluster_labels)}')


import pandas as pd

clusterDF = pd.DataFrame(data=X, columns=['ftr1', 'ftr2'])
clusterDF['target'] = y

# estimate_bandwidth()로 최적의 bandwidth 계산
best_bandwidth = estimate_bandwidth(X)
meanshift = MeanShift(bandwidth=best_bandwidth)
cluster_labels = meanshift.fit_predict(X)
print(f'최적화된 cluster labels 유형: {np.unique(cluster_labels)}')


centers = meanshift.cluster_centers_
print(f'군집 중심점 좌표:\n {centers}')


import matplotlib.pyplot as plt
clusterDF['meanshift_label'] = cluster_labels
unique_labels = np.unique(cluster_labels)
markers = ['o', 's', '^']

for label in unique_labels:
    label_cluster = clusterDF[clusterDF['meanshift_label'] == label]
    center_x_y = centers[label]
    plt.scatter(x=label_cluster['ftr1'], y=label_cluster['ftr2'],
                edgecolors='black', marker=markers[label])

    # 군집별로 산점도 적용
    plt.scatter(x=center_x_y[0], y=center_x_y[1], s=200, edgecolors='black',
                color='yellow', alpha=0.8, marker=markers[label])
    plt.scatter(x=center_x_y[0], y=center_x_y[1], s=70, edgecolors='black',
                marker='$%d$' % label)

plt.show()

print(clusterDF.groupby('target')['meanshift_label'].value_counts())


# GMM을 이용한 붓꽃 데이터 세트 군집화 # 1. GMM 군집화
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

iris = load_iris()
feature_names = ['sepal_width', 'sepal_length', 'petal_width', 'petal_length']
irisDF = pd.DataFrame(data=iris.data, columns=feature_names)
irisDF['target'] = iris.target

# GMM 군집화
gmm = GaussianMixture(n_components=3, random_state=0)
gmm.fit(iris.data)
gmm_cluster_label = gmm.predict(iris.data)

# 군집화 결과를 irisDF의 'gmm_cluster' 컬럼명으로 저장
irisDF['gmm_cluster'] = gmm_cluster_label

# target값에 따라 gmm_cluster값이 어떻게 매핑되었는지 확인
gmm_result = iris.groupby(['target'])['gmm_cluster'].value_counts()
print(f'GMM 군집화 결과:\n {gmm_result}')


# K-Mean 군집화와 결과 비교
kmeans = KMeans(n_clusters=3, init='k-means++', max_iter=300, random_state=0)
kmeans.fit(iris.data)

kmeans_result = irisDF.groupby(['target'])['kmeans_cluster'].value_counts()
print(f'K-Means 군집화 결과:\n {kmeans_result}')