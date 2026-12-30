import numpy as np
from sklearn.preprocessing import Binarizer

# 가상의 모델 예측 확률 데이터(predict_proba 결과물)
# 0일 확률, 1일 확률
pred_proba = np.array([[0.2, 0.8],
                       [0.6, 0.4],
                       [0.9, 0.1]])

# 타깃(1)에 해당하는 두 번째 열(index 1)만 추출
# 형태를 Binarizer가 사용하는 2차원 컬럼 형태로 변경(.reshape(-1, 1))
proba_class1 = pred_proba[:, 1].reshape(-1, 1)

# 커트라인을 0.5가 아닌 0.3으로 낮춘 Binarizer 생성
custom_threshold = 0.3
binarizer = Binarizer(threshold=custom_threshold)

custom_predict = binarizer.fit_transform(proba_class1)

print(f'기존 확률 데이터:\n{proba_class1}')
print(f'임계값 {custom_threshold} 적용 후 최종 예측(1 or 0):\n{custom_predict}')