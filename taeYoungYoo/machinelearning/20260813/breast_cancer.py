import pandas as pd
from sklearn.ensemble import VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import numpy as np

cancer = load_breast_cancer()

data_df = pd.DataFrame(cancer.data, columns=cancer.feature_names)
print(data_df.shape)
values, counts = np.unique(cancer.target, return_counts=True)
print(values, counts)

# print(data_df.head(3))
# print(data_df.info())


# 앙상블: 보팅 예제(위스콘신 유방암 데이터 세트)
lr_clf = LogisticRegression(solver='liblinear')
knn_clf = KNeighborsClassifier(n_neighbors=8)

# 개별 모델을 소프트 보팅 기반의 앙상블 모델로 구현한 분류기
vo_clf = VotingClassifier(estimators=[('LR', lr_clf), ('KNN', knn_clf)], voting='soft')

X_train, X_test, y_train, y_test = train_test_split(cancer.data, cancer.target, test_size=0.2, random_state=156)


# VotingClassifier 학습/예측/평가
vo_clf.fit(X_train, y_train)
pred = vo_clf.predict(X_test)

prob_result = vo_clf.predict_proba(X_test)
print(f'pred: {prob_result[0]}')
print(f'Voting 분류기 정확도: {accuracy_score(y_test, pred):.4f}')

# 개별 모델의 학습/예측/평가.
classifier = [lr_clf, knn_clf]


