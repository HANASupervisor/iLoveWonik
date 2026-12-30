# 불균형한 데이터세트에서 정확도는 모델의 실제 성능을 심각하게 왜곡
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.base import BaseEstimator
from sklearn.metrics import accuracy_score
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


class MyFakeClassifier(BaseEstimator):
    def fit(self, X, y):
        pass

    def predict(self, X):
        return np.zeros((len(X), 1), dtype=bool)


# 사이킷런의 내장 데이터 셋인 MNIST 데이터 로딩
digits = load_digits()

print(digits.data)
print('### digits.data.shape:', digits.data.shape)
print(digits.target)
print('### digits.target.shape:', digits.target.shape)

from sklearn.datasets import load_digits
import matplotlib.pyplot as plt

digits = load_digits()

# 첫 번째 데이터 확인
print(digits.data[0])
print(digits.data[0].shape)   # (64,)

# 64개 → 8 x 8로 변환
image = digits.data[0].reshape(8, 8)

# 시각화
plt.imshow(image, cmap='gray')
plt.title(f"Label: {digits.target[0]}")
plt.axis('off')
plt.show()



y = (digits.target == 7).astype(int)

X_train, X_test, y_train, y_test = train_test_split(digits.data, y, random_state=11)

# 불균형 레이블 데이터 분포도 확인,
print('레이블 테스트 세트 크기:', y_test.shape)
print('테스트 세트 레이블 0과 1의 분포도')
print(pd.Series(y_test).value_counts())

# Dummy Classifier로 학습/예측/정확도 평가
fakeclf = MyFakeClassifier()
fakeclf.fit(X_train, y_train)
fakepred = fakeclf.predict(X_test)
print(f'모든 예측을 0으로 하여도 정확도는: {accuracy_score(y_test, fakepred):.3f}')