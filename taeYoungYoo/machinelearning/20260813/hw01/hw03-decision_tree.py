import numpy as np
import pandas as pd
import my_function
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

import matplotlib.pyplot as plt
import seaborn as sns


social_data = pd.read_csv('Social_Network_Ads.csv')
print(social_data.info())

# 1-1 labelencoder 이용해서 레이블 인코딩 변환
labelencoder = LabelEncoder()
social_data['Gender'] = labelencoder.fit_transform(social_data['Gender'])
# print(social_data['Gender'])

# 1-2 필요없는 User ID, Gender 날림
sns_df = social_data.drop(['User ID'], axis=1)
print(sns_df.info())

# 1-3 heatmap 찍기
sns_df_corr = sns_df.corr()
# print(sns_df_corr)
sns.heatmap(sns_df_corr, annot=True)
plt.title('Correlation Matrix')
plt.show()

# gender 버려
sns_df = sns_df.drop(['Gender'], axis=1)

# 1-4 데이터 분할
X_train, X_test, y_train, y_test = train_test_split(sns_df.iloc[:, 0:2], sns_df.iloc[:, 2], test_size=0.25, random_state=42)

# print(sns_df)
# 1-5 standardscaler 적용
standardscaler = StandardScaler()
X_train = standardscaler.fit_transform(X_train)
X_test = standardscaler.transform(X_test)

# 모델 학습 및 예측
# decisiontreeclassifier 사용하여 학습 및 결과 예측
dt_cls = DecisionTreeClassifier(random_state=42)

dt_cls.fit(X_train, y_train)
y_pred = dt_cls.predict(X_test)
y_pred_proba = dt_cls.predict_proba(X_test)

print(sns_df.columns)
feature_names = ['Age', 'EstimatedSalary']
target_names = sns_df['Purchased'].unique().astype(str).tolist()

# graphviz이용하여 트리 시각화
import graphviz
from sklearn.tree import export_graphviz

export_graphviz(dt_cls, out_file='tree.dot', class_names=target_names,
                feature_names=feature_names, impurity=True, filled=True)

# 위에서 생성된 tree.dot파일을 Graphviz로 읽고 시각화
with open("tree.dot") as f:
    dot_graph = f.read()

src = graphviz.Source(dot_graph)
src.view(filename='tree_minsamplesplit_2')


# 모델 성능 평가 
print(my_function.evaluate_model(y_test, y_pred, y_pred_proba[:, 1]))

# print(y_test.shape)
# roc-auc 그래프 그리기
my_function.draw_roc_curve(dt_cls, X_test, y_test)
my_function.precision_recall_curve_plot(y_test, y_pred_proba[:,1])

new_y_pred = {'Age': [45], 'EstimatedSalary': [97000]}
test_df = pd.DataFrame(new_y_pred)
print(test_df)
test_df = pd.DataFrame(
    standardscaler.transform(test_df),
    columns=['Age', 'EstimatedSalary']
)

new_y_pred = dt_cls.predict(test_df)

if new_y_pred == 1:
    print(f'예측 결과: [{new_y_pred[0]}] -> 이 고객은 상품을 구매할 것입니다. ')
elif new_y_pred == 0:
    print(f'예측 결과: [{new_y_pred[0]}] -> 이 고객은 상품을 구매하지 않을 것입니다. ')