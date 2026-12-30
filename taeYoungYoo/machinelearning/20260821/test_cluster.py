# 군집화 알고리즘 테스트 데이터 생성
# 가상의 데이터 만들어서 군집분석해서 정확한 분류기준점 찾아보기
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs

X, y = make_blobs(n_samples=200, n_features=2, centers=3, cluster_std=0.8, random_state=0)
print(f'X.shape: {X.shape}, y.shape: {y.shape}')

# y target값의 분포를 확인
unique, counts = np.unique(y, return_counts=True)
print(f'unique: {unique}, counts: {counts}')

# 데이터 프레임으로 변환: ftr: feature
clusterDF = pd.DataFrame(data=X, columns=['ftr1', 'ftr2'])
clusterDF['target'] = y
print(clusterDF.head(3))

# 군집화 분포 확인
target_list = np.unique(y)

# 각 타겟별 산점도의 마커 값
markers = ['o', 's', '^']

# 3개의 군집 영역으로 구분한 데이터 세트를 생성했으므로
# target_list는 [0, 1, 2] target=0, target=1, target=2로 scatter plot을 marker별로 ㅅ애성
for target in target_list:
    target_cluster = clusterDF[clusterDF['target'] == target]
    plt.scatter(x=target_cluster['ftr1'], y=target_cluster['ftr2'], edgecolor='k', marker=markers[target])

plt.show()


# KMeans 객체를 이용해 X데이터를 K-Means 클러스터링 수행
kmeans = KMeans(n_clusters=3, init='k-means++', max_iter=200, random_state=0)
cluster_labels = kmeans.fit_predict(X)
clusterDF['kmeans_label'] = cluster_labels

# cluster_centers는 개별 클러스터의 중심 위치 좌표 시각화를 위해 추출
centers = kmeans.cluster_centers_
print(f'centers: {centers}')

unique_labels = np.unique(cluster_labels)
print(f'unique_labels: {unique_labels}, counts: {len(unique_labels)}')

print(clusterDF.groupby('target')['kmeans_label'].value_counts())

## 군집별 중심 위치 좌표에 군집 레이블 번호 표시
markers = ['o', 's', '^']

for label in unique_labels:
    label_cluster = clusterDF[clusterDF['kmeans_label'] == label]
    center_x_y = centers[label]

    plt.scatter(
        x=label_cluster['ftr1'],
        y=label_cluster['ftr2'],
        edgecolor='k',
        marker=markers[label]
    )

    # 군집별 중심 위치 좌표 시각화
    plt.scatter(
        x=center_x_y[0],
        y=center_x_y[1],
        s=200,
        color='white',
        alpha=0.9,
        edgecolor='k',
        marker=markers[label]
    )

    plt.scatter(
        x=center_x_y[0],
        y=center_x_y[1],
        s=70,
        color='k',
        edgecolor='k',
        marker='$%d$' % label
    )

plt.show()