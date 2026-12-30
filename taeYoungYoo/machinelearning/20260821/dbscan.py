from sklearn.cluster import DBSCAN
from sklearn.datasets import load_iris
import pandas as pd
from sklearn.decomposition import PCA
from cluster_plot import visualize_cluster_plot

iris = load_iris()
feature_names = ['sepal_width', 'sepal_length', 'petal_width', 'petal_length']
irisDF = pd.DataFrame(data=iris.data, columns=feature_names)

epsilon = 0.6 # 반경값 변경 후 noise point 변경 비교(0.6 -> 0.8로 변경)
dbscan = DBSCAN(eps=epsilon, min_samples=8, metric='euclidean')

dbscan_labels = dbscan.fit_predict(iris.data)

irisDF['dbscan_labels'] = dbscan_labels
irisDF['target'] = iris.target

iris_result = irisDF.groupby('target')['dbscan_labels'].value_counts()
print(iris_result)

++++++++++++++++++++++++++++++++++++++++++++++++++++++