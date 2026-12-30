from sklearn.metrics import f1_score, confusion_matrix

y_true = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
predict_probs = [0.1, 0.2, 0.4, 0.6, 0.3, 0.5, 0.7, 0.8, 0.9, 0.95]

threshold = 0.5 #  기준 임계값 기준

# 확률 점수를 0또는 1의 최종 예측 라벨로 변환
y_pred = [1 if pred_num >= threshold else 0 for pred_num in predict_probs]
print(y_pred)

# f1 score 계산
f1 = f1_score(y_true, y_pred)

cm = confusion_matrix(y_true, y_pred, labels=[0, 1])
print(f'임계값 {threshold} 기준 오차 행렬:\n {cm}')
print(f"F1 Score 결과: {f1:.4f}")