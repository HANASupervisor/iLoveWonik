# K-Fold 교차 검증의 문제점
import pandas as pd
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import KFold
from sklearn.model_selection import StratifiedKFold
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
iris_df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
iris_df['label'] = iris.target
print(iris_df['label'].value_counts())

kfold = KFold(n_splits=3)
#kfold.split(X)는 폴드 세트를 3번 반복
n_iter = 0
for train_index, test_index in kfold.split(iris_df):
    n_iter += 1
    label_train = iris_df['label'].iloc[train_index]
    label_test = iris_df['label'].iloc[test_index]
    print('## 교차검증: {0}'.format(n_iter))
    print('학습 레이블 데이터 분포:\n', label_train.value_counts())
    print('검증 레이블 데이터 분포:\n', label_test.value_counts())


skf = StratifiedKFold(n_splits=3)
n_iter = 0

for train_index, test_index in skf.split(iris_df, iris_df['label']):
    n_iter += 1
    label_train = iris_df['label'].iloc[train_index]
    label_test = iris_df['label'].iloc[test_index]
    print('## 교차 검증: {0}'.format(n_iter))
    print('학습 레이블 데이터 분포:\n', label_train.value_counts())
    print('검증 레이블 데이터 분포:\n', label_test.value_counts())


# Stratified K-Fold를 이용한 Decision Tree 예제
from sklearn.metrics import accuracy_score

dt_clf = DecisionTreeClassifier(random_state=42)
skfold = StratifiedKFold(n_splits=3)
n_iter=0
cv_accuracy=[]
features = iris.data
label= iris.target

for train_index, test_index in skfold.split(features, label):
    X_train, X_test = features[train_index], features[test_index]
    y_train, y_test = label[train_index], label[test_index]
    dt_clf.fit(X_train, y_train) # 학습
    pred = dt_clf.predict(X_test)

    n_iter += 1
    accuracy = np.round(accuracy_score(y_test, pred), 4)
    train_size = X_train.shape[0]
    test_size = X_test.shape[0]
    print(f'\n#{n_iter} 교차 검증 정확도: {accuracy},' 
          f'학습 데이터 크기: {train_size}, 검증 데이터 크기: {test_size}')
    print(f"#{n_iter} 검증 세트 인덱스: {test_index}")
    cv_accuracy.append(accuracy)

print(f"\n## 교차 검증별 정확도: {np.round(cv_accuracy, 4)}")
print(f"## 평균 검증 정확도: {np.round(np.mean(cv_accuracy), 4)}")





# 그렇다면 사이킷런의 교차검증은 어떻게 할수 있을까?
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_val_score, cross_validate
from sklearn.datasets import load_iris

iris_data = load_iris()
dt_clf = DecisionTreeClassifier(random_state=42)

data = iris_data.data
label = iris_data.target

# 성능 지표는 정확도(accuracy), 교차 검증세트는 3개
scores = cross_val_score(dt_clf, data, label, scoring='accuracy', cv = 3)
print('교차 검증별 정확도:',np.round(scores, 4))
print('평균 검증 정확도:',	np.round(np.mean(scores), 4))


