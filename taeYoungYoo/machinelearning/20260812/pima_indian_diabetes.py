import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, roc_auc_score
from sklearn.metrics import f1_score, confusion_matrix, roc_curve, precision_recall_curve
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression


# 수정된 get_clf_eval() 함수
def get_clf_eval(y_test, y_pred, pred_proba=None):
    # confusion_matrix, accuracy, precision, recall, f1_score roc-auc
    confusion = confusion_matrix(y_test, y_pred)
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)

    roc_auc = roc_auc_score(y_test, pred_proba)
    print('오차 행렬')
    print(confusion)
    # ROC-AUC print 추가
    print('정확도: {0:.4f}, 정밀도: {1:.4f},  재현율: {2:.4f},' \
    f'f1: {3:.4f}, AUC: {4:.4f}'.format(accuracy, precision, recall, f1, roc_auc))


# precision_recall_curve_plot 함수 만들기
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

diabetes_data =	pd.read_csv('diabetes.csv')
print(diabetes_data['Outcome'].value_counts())
print(diabetes_data.info())

# 피처 데이터 세트 X, 레이블 데이터 세트 y를 추출
# 맨 끝이 Outcome 컬럼으로 레이블 값임. 컬럼 위치 -1을 이용해 추출
X_train, X_test, y_train, y_test = train_test_split(diabetes_data.iloc[:, :-1], diabetes_data.iloc[:, -1], test_size=0.2, random_state=156, stratify=diabetes_data.iloc[:, -1])

# 로지스틱 회귀로 학습, 예측 및 평가 수행
lr_clf = LogisticRegression(solver='liblinear')
lr_clf.fit(X_train, y_train)
pred = lr_clf.predict(X_test)
pred_proba = lr_clf.predict_proba(X_test)[:, 1]

get_clf_eval(y_test, pred, pred_proba)
precision_recall_curve_plot(y_test, pred_proba)
print(diabetes_data.describe())


# min() 값이 0인 피처의 건수 및 퍼센트 비율 조사
# 0값을 검사할 피처명 리스트 객체 설정
zero_features = ['Glucose',	'BloodPressure','SkinThickness','Insulin','BMI']

# 전체 데이터 건수
total_count = diabetes_data['Glucose'].count()

# 피처별로 반복하면서 데이터 값이 0인 데이터 건수 추출하고, 퍼센트 계산
for feature in zero_features:
	zero_count =	diabetes_data[diabetes_data[feature]	==	0][feature].count()
	percent_zero =	(zero_count *100)/	total_count
	print(f'{feature} 0	건수는 {zero_count},	퍼센트는 {percent_zero:.2f} %')


# zero_features 리스트 내부에 저장된 개별 피처들에 대해서 0값을 평균 값으로 대체
mean_zero_features = diabetes_data[zero_features].mean()
diabetes_data[zero_features] = diabetes_data[zero_features].replace(0, mean_zero_features)

# 기존에 가장 많은 0값을 가졌던 ['Insulin'] 컬럼의 값 확인
print(diabetes_data[diabetes_data['Insulin'] == 0])

X = diabetes_data.iloc[:, :-1]
y = diabetes_data.iloc[:, -1]

# StandardScaler 클래스를 이용해 피처 데이터 세트에 일괄적으로 스케일링 적용
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=156, stratify=y)

# 로지스틱 회귀로 학습, 예측 및 평가 수행
lr_clf = LogisticRegression()
lr_clf.fit(X_train, y_train)
pred = lr_clf.predict(X_test)
pred_proba = lr_clf.predict_proba(X_test)

get_clf_eval(y_test, pred, pred_proba)

from sklearn.preprocessing import Binarizer
#	threshold 값의 변화에 따른 평가 지표 비교
print('Threashold 변화에 따른 평가 지표 변화 비교')
def get_eval_by_threshold(y_test, pred_proba_c1, thresholds):
	#	thresholds 리스트의 값을 차례로 반본하면서 평가 수행
    for custom_threshold in thresholds:
	    binarizer =	Binarizer(threshold=custom_threshold)
	    custom_predict = binarizer.fit_transform(pred_proba_c1)
		print('임계값:',custom_threshold)
		get_clf_eval(y_test ,	custom_predict,	pred_proba_c1)
		print('-'	* 90)


thresholds =	[0.3	,	0.33	,0.36,0.39,	0.42	,	0.45	,0.48,	0.50]
pred_proba =	lr_clf.predict_proba(X_test)
positive_proba =	pred_proba[:,	1].reshape(-1,	1)
get_eval_by_threshold(y_test,	positive_proba,	thresholds)