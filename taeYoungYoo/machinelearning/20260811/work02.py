import numpy as np
from sklearn.preprocessing import OneHotEncoder
import pandas as pd

print("""--------------------------------------------------
문제 1.2: 범주형 데이터 전처리 (원-핫 인코딩)
--------------------------------------------------
[1단계] Scikit-Learn의 OneHotEncoder 수행""")


brands = ['현대', '기아', '테슬라', 'BMW', '현대', '현대', '벤츠', '벤츠']
brands = np.array(brands).reshape(-1, 1)
print('2차원 배열로 변환된 형태:')
print(brands)

onehot_encoder = OneHotEncoder()
scale_brands = onehot_encoder.fit_transform(brands)
# print(scale_brands)
# print(type(scale_brands))
print('원-핫 인코딩 데이터 (밀집 행렬):')
print(scale_brands.toarray())
# print(type(scale_brands))
print(f'원-핫 인코딩 데이터 차원: {scale_brands.shape}')

print('[2단계] Pandas의 get_dummies 수행')


# 데이터 변환을 위해서는 2차원으로 만들어주어야한다.
brands = ['현대', '기아', '테슬라', 'BMW', '현대', '현대', '벤츠', '벤츠']
brands = pd.DataFrame(np.array(brands).reshape(-1), columns=['brand'])
print(brands)

print('pd.get_dummies() 적용 결과:')
onehot_encoding = pd.get_dummies(brands, dtype=int)
print(onehot_encoding)