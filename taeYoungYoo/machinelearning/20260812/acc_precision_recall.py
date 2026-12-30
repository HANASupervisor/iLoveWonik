from sklearn.metrics import accuracy_score, recall_score, precision_score, confusion_matrix

def get_metrics(y_true, y_pred):
    confusion = confusion_matrix(y_true, y_pred)

    accuracy = accuracy_score(y_true, y_pred)

    precision = precision_score(y_true, y_pred)

    recall = recall_score(y_true, y_pred)

    print('오차 생성')
    print(confusion)
    print(f'정확도: {accuracy}')
    print(f'정밀도: {precision}')
    print(f'재현율: {recall}')

# 실습용 가상 데이터
# y_true: 실제 정답 (음성: 0, 양성: 1)
# y_pred: 모델의 예측값
y_true = [0, 1, 0, 1, 0, 1, 1, 0, 1, 0]
y_pred = [0, 1, 1, 1, 0, 0, 1, 0, 1, 1]

get_metrics(y_true, y_pred)


