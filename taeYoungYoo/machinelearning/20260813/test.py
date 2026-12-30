from sklearn.datasets import load_iris
import pandas as pd


iris_df = load_iris()

# data
X = iris_df.data
X_columns = iris_df.feature_names
y = iris_df.target
y_label_name = iris_df.target_names
y_columns = ['target_name']

print(X)
print(X_columns)
print(y)
print(y_columns)

# 데이터 프레임 만들어
X = pd.DataFrame(X, columns=X_columns)
y = pd.DataFrame(y, columns=y_columns)

# DataFrame 합치기
df = pd.concat([X, y], axis=1)
print(df.groupby('target_name'))

# 



# print(type(X))
# print(type(y))