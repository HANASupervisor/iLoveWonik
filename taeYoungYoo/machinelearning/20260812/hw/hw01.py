from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
from sklearn.metrics import roc_auc_score, roc_curve
from sklearn.preprocessing import Binarizer

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# 데이터 호출
cancer_df = load_breast_cancer()
cancer = pd.DataFrame(cancer_df.data, columns=cancer_df.feature_names)
cancer['target'] = cancer_df.target

# 데이터 프레임 만들었으니 타깃 데이터의 0과 1을 서로 뒤집어 악성이 1이되도록 변경
cancer['target'] = np.where(cancer['target'] == 1, 0, 1)
# print(cancer['target'].value_counts())
print('[Step 1 완료] 타깃 데이터 0과 1을 성공적으로 변환')

# X랑 y를 나눈다.
X = cancer.iloc[:, :-1]
y = cancer.iloc[:, -1]

# 데이터 쪼개기
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=156)

# 모델 생성
lr_cls = LogisticRegression(solver='liblinear')

# 모델 학습
lr_cls.fit(X_train, y_train)

# 모델 예측
pred = lr_cls.predict(X_test)
pred_prob = lr_cls.predict_proba(X_test)[:, 1]

# print(pred)
# print(pred_prob)

def evaluate_model(y_test, pred=None, pred_prob=None):
    # 혼동행렬 계산하는 함수
    confusion = confusion_matrix(y_test, pred)
    # 정확도 계산하는 함수
    accuracy = accuracy_score(y_test, pred)
    # 정밀도 계산하는 함수
    precision = precision_score(y_test, pred)
    # 재현율 계산하는 함수
    recall = recall_score(y_test, pred)
    # f1-score 계산하는 함수
    f1 = f1_score(y_test, pred)
    # roc-auc score 계산하는 함수
    roc_auc = roc_auc_score(y_test, pred_prob)
    
    print(f"오차 행렬(Confusion Matrix):\n {confusion}\n 정확도: {round(accuracy, 4)}, 정밀도: {round(precision, 4)}, 재현율: {round(recall, 4)}, F1: {round(f1, 4)}, AUC: {round(roc_auc, 4)}")

    return confusion, accuracy, precision, recall, f1, round(roc_auc, 4)


print()
print('[Step 2] 기본 임계값(0.5) 적용 시 모델 성능')
evaluate_model(y_test, pred, pred_prob)


# [Step 3] 임계값을 0.2로 낮춘 후의 모델 성능
print('[Step 3] 임계값을 0.2로 낮춘 후의 모델 성능')
# pred_prob: 예측 확률
pred_class1 = pred_prob.reshape(-1, 1)

# 3. 커트라인을 0.5가 아닌 0.2으로 낮춘 Binarizer 생성
custom_threshold = 0.2
binarizer = Binarizer(threshold=custom_threshold)

# custom_predict
custom_predict= binarizer.fit_transform(pred_class1)

evaluate_model(y_test, custom_predict, pred_class1)
print(f'[Step 4] 최종 ROC-AUC 점수: {round(roc_auc_score(y_test, pred_class1), 4)}')

# confusion matrix 시각화(히트맵으로)
sns.heatmap(confusion_matrix(y_test, custom_predict), annot=True, fmt='d', cmap='Blues', annot_kws={"size": 15})
plt.title('Confusion Matrix(Threshold=0.2)')
plt.xlabel('Predicted Label [0: Normal, 1: Cancer]')
plt.ylabel('True Label [0: Normal, 1: Cancer]')
plt.show()


# roc_curve를 그리고 싶으면 요소를 추출하고 거기서 그려야한다.
fprs, tprs, thresholds = roc_curve(y_test, pred_class1)
plt.plot(fprs, tprs, label=f'ROC Curve(AUC = {round(roc_auc_score(y_test, pred_class1), 3)})', color='red')
plt.plot([0, 1], [0, 1], 'k--',label='Random Guess', color='black',)
plt.title('ROC Curve Analysis')
plt.legend()
plt.grid()
plt.show()

