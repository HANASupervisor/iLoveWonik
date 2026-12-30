from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, roc_auc_score, f1_score
from sklearn.metrics import roc_curve, precision_recall_curve
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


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


def draw_roc_curve(model, X_test, y_test):
    # Positive Class(1)에 대한 예측 확률
    pred_proba = model.predict_proba(X_test)[:, 1]

    # ROC Curve 계산
    fpr, tpr, thresholds = roc_curve(y_test, pred_proba)

    # AUC 계산
    auc_score = roc_auc_score(y_test, pred_proba)

    # ROC Curve 시각화
    plt.figure(figsize=(8, 6))

    plt.plot(
        fpr,
        tpr,
        label=f'ROC Curve (AUC = {auc_score:.4f})'
    )

    # 랜덤 분류 기준선
    plt.plot(
        [0, 1],
        [0, 1],
        linestyle='--',
        label='Random'
    )

    plt.xlabel('False Positive Rate (FPR)')
    plt.ylabel('True Positive Rate (TPR)')
    plt.title('ROC Curve')
    plt.legend()
    plt.grid()

    plt.show()


def precision_recall_curve_plot(y_test=None, pred_proba_c1=None):
    # threshold ndarray와 이 threshold에 따른 정밀도, 재현율 ndarray 추출.
    precisions, recalls, thresholds = precision_recall_curve(y_test, pred_proba_c1)

    # X축을 threshold값으로 Y축은 정밀도, 재현율 값으로 각각 Plot 수행. 정밀도는 점선으로 표시
    plt.figure(figsize=(8, 6))
    threshold_boundary = thresholds.shape[0]
    plt.plot(thresholds, precisions[0: threshold_boundary], linestyle='--', label='precision')
    plt.plot(thresholds, recalls[0: threshold_boundary], label='recall')

    # threshold 값 X 축의 Scale을 0.1 단위로 변경
    start, end= plt.xlim()
    plt.xticks(np.round(np.arange(start, end, 0.1), 2))

    # x축, y축 label과 legend, 그리고 grid 설정
    plt.xlabel('Threshold value')
    plt.ylabel('Precision and Recall value')
    plt.legend()
    plt.grid()
    plt.show()