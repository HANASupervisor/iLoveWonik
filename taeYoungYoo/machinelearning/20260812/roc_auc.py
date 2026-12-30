import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_curve, roc_auc_score


# 데이터 로드 및 분할
cancer = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(cancer.data, cancer.target, test_size=0.3, random_state=156)

# 로지스틱 회귀모델 학습
lr_clf = LogisticRegression(solver='liblinear')
lr_clf.fit(X_train, y_train)

# 3.  1일 예측 확률값 추출
pred_proba_class1 = lr_clf.predict_proba(X_test)[:, 1]

# 4.  roc_curve()를 통해 그래프를 그릴 X축(FPR), Y축(TPR) 좌표 뽑아내기
fprs, tprs, thresholds = roc_curve(y_test, pred_proba_class1)

# 5. roc_auc_score()를 통해 곡선 아래 면적 점수 계산하기
auc_score = roc_auc_score(y_test, pred_proba_class1)

plt.figure(figsize=(8, 6))

# 모델이 만든 둥근 곡선 그리기
plt.plot(fprs, tprs, label=f"ROC Curve (AUC = {auc_score:.3f})", color='red')

plt.plot([0, 1], [0, 1], 'k--', label='Random Guess')

# X, Y축 라벨과 범례 설정
plt.title('ROC Curve Analysis', fontsize=15)
plt.xlabel('FPR (1 - Specificity)', fontsize=12)
plt.ylabel('TPR (Sensitivity)', fontsize=12)
plt.legend(loc='lower right', fontsize=12)
plt.grid(True)
plt.show()

print(f"최종 평가 점수 (ROC-AUC): {auc_score:.4f}")