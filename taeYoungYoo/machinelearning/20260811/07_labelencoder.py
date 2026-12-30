from sklearn.preprocessing import LabelEncoder

items = ['TV', '냉장고', '전자레인지', '컴퓨터', '선풍기', '선풍기', '믹서', '믹서']

# LabelEncoder 객체 생성 후, fit()과 transform()으로 label인코딩 수행.
encoder = LabelEncoder()

labels = encoder.fit_transform(items)
print('인코딩 변환값:', labels) # [0 1 4 5 3 3 2 2]

print('인코딩 클래스:', encoder.classes_) # ['TV' '냉장고' '믹서' '선풍기' '전자레인지' '컴퓨터']
print('디코딩 원본 값:', encoder.inverse_transform([4, 5, 2, 0, 1, 1, 3, 3])) # ['전자레인지' '컴퓨터' '믹서' 'TV' '냉장고' '냉장고' '선풍기' '선풍기']


# 데이터 인코딩: 원핫 인코딩
from sklearn.preprocessing import OneHotEncoder
import numpy as np

items = ['TV', '냉장고', '전자레인지', '컴퓨터', '선풍기', '선풍기', '믹서', '믹서']
# 2차원 ndarray로 변환
items = np.array(items).reshape(-1, 1)

# 원-핫 인코딩 적용
oh_encoder = OneHotEncoder()
oh_labels = oh_encoder.fit_transform(items)
print(oh_labels)

# OneHotEncoder로 변환한 결과는 희소 행렬이므로
# toarray()를 이용해 밀집 행렬로 변환
print('원-핫 인코딩 데이터')
print(oh_labels.toarray())
print('원-핫 인코딩 데이터 차원')
print(oh_labels.shape)


# 원-핫 인코딩 예제: Pandas의 get_dummies() 사용
import pandas as pd

df = pd.DataFrame({'item': ['TV', '냉장고', '전자레인지', '컴퓨터', '선풍기', '선풍기', '믹서', '믹서']})

print(pd.get_dummies(df, dtype=int))

