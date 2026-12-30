# K-Fold CrossValidation
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import KFold
import numpy as np
from sklearn.datasets import load_iris

# 데이터 로드하고
iris = load_iris()

# 독립변수들 sepal length, sepal width, petal length, petal width 불러오기
features = iris.data

# 예측하고자하는 값이 저장된 변수 로드하고
label = iris.target

dt_clf = DecisionTreeClassifier(random_state=42)

kfold = KFold(n_splits=5)
cv_accuracy = [] # fold 세트별 정확도를 담을 리스트

print('붓꽃 데이터 세트 크기:', features.shape[0])

n_iter = 0
# KFold 객체의 split()호출: 폴드별 학습용, 검증용 테스트의 row 인덱스를 array로 반환
for train_index, test_index in kfold.split(features):
    # kfold.split()으로 반환된 인덱스를 이용하여 학습용, 검증용 테스트 데이터 추출
    X_train, X_test = features[train_index], features[test_index]
    y_train, y_test = label[train_index], label[test_index]

    dt_clf.fit(X_train, y_train) # 학습 
    pred = dt_clf.predict(X_test) # 예측
    n_iter += 1 # 몇번째 crossvalidation 과정에서 값인지를 프린트해주기위해 생성한 값

    accuracy = np.round(accuracy_score(y_test, pred), 4) # 정확도 예측하고 4자리수 반올림해서 accuracy에 할당
    train_size = X_train.shape[0]
    test_size = X_test.shape[0]
    print(f'#{n_iter} 교차 검증 정확도: {accuracy},'
          f'학습 데이터 크기: {train_size}, 검증 데이터 크기: {test_size}')
    print(f'#{n_iter} 검증 세트 인덱스 : {test_index}')
    cv_accuracy.append(accuracy)

print(f'\n## 평균 검증 정확도: {np.mean(cv_accuracy)}') # 각 반복별 평균 정확도 계산


