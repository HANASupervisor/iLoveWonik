from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
import pandas as pd

# =========================================
# 1. 데이터 로드
# =========================================
iris = load_iris()

irisDF = pd.DataFrame(
    data=iris.data,
    columns=['sepal_length', 'sepal_width',
             'petal_length', 'petal_width']
)

# 실제 target
irisDF['target'] = iris.target


# =========================================
# 2. KMeans 군집화
# =========================================
kmeans = KMeans(
    n_clusters=3,
    init='k-means++',
    max_iter=300,
    random_state=0
)

kmeans.fit(iris.data)

irisDF['cluster'] = kmeans.labels_


# =========================================
# 3. PCA 2차원 축소
# =========================================
pca = PCA(n_components=2)

pca_transformed = pca.fit_transform(iris.data)

irisDF['pca_x'] = pca_transformed[:, 0]
irisDF['pca_y'] = pca_transformed[:, 1]


# =========================================
# 4. 시각화
#
# marker → 실제 target
# color  → KMeans cluster
# =========================================

markers = {
    0: 'o',   # setosa
    1: 's',   # versicolor
    2: '^'    # virginica
}

colors = {
    0: 'red',
    1: 'blue',
    2: 'green'
}


plt.figure(figsize=(10, 7))

for target in range(3):

    # 실제 target별 데이터 추출
    target_df = irisDF[irisDF['target'] == target]

    for cluster in range(3):

        # 실제 target + 예측 cluster 조합 추출
        temp_df = target_df[target_df['cluster'] == cluster]

        plt.scatter(
            temp_df['pca_x'],
            temp_df['pca_y'],

            # 실제 정답 → marker
            marker=markers[target],

            # KMeans 결과 → color
            color=colors[cluster],

            s=70,
            alpha=0.7
        )


plt.xlabel('PCA 1')
plt.ylabel('PCA 2')
plt.title('Iris : True Target(marker) vs KMeans Cluster(color)')

plt.show()