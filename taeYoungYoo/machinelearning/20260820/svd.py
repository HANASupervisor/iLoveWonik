import numpy as np
import pandas as pd
from numpy.linalg import svd

ratings = [
    [5, 5, 0, 0, 1],
    [4, 5, 0, 0, 1],
    [0, 0, 5, 4, 1],
    [0, 1, 4, 5, 0]
]

movies = ['다이하드(액션)', '어벤져스(액션)', '타이타닉(로맨스)', '노트북(로맨스)', '인터스텔라(SF)']
users = ['Alice', 'Bob', 'Charlie', 'Daniel']

df = pd.DataFrame(ratings, index=users, columns=movies)

print('1. 원본 데이터(사용자별 영화 평점표)')
print(df)
print('-'* 50)

Rating = df.values
U, Sigma, Vt = svd(Rating, full_matrices=False)

print('2. Sigma(특이값 = 숨겨진 장르의 중요도 점수)')
print(np.round(Sigma, 2))
print()


# 2. U행렬(사용자-장르 취향표)
print('3. U행렬(사용자가 어떤 장르를 좋아하는가?)')
print(np.round(U, 2))
print()


# 3. Vt행렬(장르 - 영화 특성표)
print('4. Vt 행렬(각 영화는 어떤 장르로 이루어져야하는가)')
print(np.round(Vt, 2))
print()


# 4. 분해된 행렬로 원본 복원하기
Sigma_matrix = np.diag(Sigma)

# 세 행렬을 차례대로 곱함: dot()
reconstructed_R = np.dot(U, np.dot(Sigma_matrix, Vt))

print('5. 복원된 행렬(U * Sigma * Vt)')
reconstructed_df = pd.DataFrame(np.round(reconstructed_R, 1), index=users, columns=movies)
print(reconstructed_df)