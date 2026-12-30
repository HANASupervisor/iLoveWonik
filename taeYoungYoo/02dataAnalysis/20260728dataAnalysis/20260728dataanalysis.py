# 6sigma
# 정규분포따를때 이상치라고하는것은 z score바깥쪽에 있는 것
# 정규 분포를 가정하여, 평균에서 표준편차의 몇 배 떨어져있는지 측정
import numpy as np
# 이상치 포함: 150은 이상치
scores = np.array([80, 82, 85, 87, 90, 92, 95, 150, 78, 88])
print(f'원본 데이터: {scores}')
print(f'평균: {np.mean(scores):.2f}')
print(f'표준편차: {np.std(scores):.2f}')

# Z-score 계산
mean = np.mean(scores)
std = np.std(scores)
z_scores = np.abs((scores-mean) / std)
print(f'Z-scores: {z_scores}')

# 이상치 탐지 (|Z| > 2 기준)
threshold = 2
outlier_mask = z_scores > threshold
outlier_indices = np.where(outlier_mask) # (array([7]),)
# 숫자 7만 가져오기위해 슬라이싱 진행
outlier_indices = np.where(outlier_mask)[0] # (array([7]),)
print(f'이상치 인덱스: {outlier_indices}')

outlier_values = scores[outlier_mask]
print(f'이상치 값: {outlier_values}')


# 이상치 탐지 방법 2
scores = np.array([80, 82, 85, 87, 90, 92, 95, 150, 78, 88])
# 사분위수 계산
Q1 = np.percentile(scores, 25)
Q3 = np.percentile(scores, 75)
IQR = Q3 - Q1
print(f'Q1(25th percentile): {Q1}')
print(f'Q3(75th percentile): {Q3}')
print(f'IQR: {IQR}')

# 이상치 경계 계산
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print(f'정상 범위: [{lower_bound:.2f}, {upper_bound:.2f}]')
# 이상치 찾기
outlier_mask = (scores < lower_bound) | (scores > upper_bound)
outliers = scores[outlier_mask]
outlier_indices = np.where(outlier_mask)[0]

print(f'이상치 인덱스: {outlier_indices}')
print(f'이상치 값: {outliers}')


import numpy as np

x = np.array([1, 2, 3, 4, 5])
y = np.array([5, 4, 3, 2, 1])

result = np.cov(x, y) # 불편 분산(ddof=1)으로 계산됨
print(result)
print(result[0,1])

print(np.var(x))
print(np.var(y))

x = np.array([1, 2, 3, 4, 5])
y = np.array([10, 9, 2, 6, 4])

result = np.corrcoef(x, y)
print(f'상관행렬:\n {result}')
print(f'상관계수: {result[0, 1]:.2f}')

data = np.array([[1, 2, 3],
                 [5, 6, 7],
                 [9, 10, 11]])

# rowvar = True: 각 행이 서로 다른 샘플(기본값)
# rowvar = False: 각 열이 서로 다른 샘플
print(np.corrcoef(data, rowvar=True))
# import pandas as pd
# result = pd.DataFrame(x, y)
# print(result.corr())


# 공분산, 상관계수 예제(아이스크림 판매량과 기온 관계)
import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib

np.set_printoptions(precision=2, suppress=True) # 이거 뭐임?

# x: 15 ~ 35T에서 기온 30일간 샘플링
np.random.seed(42)
x = np.random.uniform(15, 35, 30)

# y: 판매량(기온이 오를수록 판매량도 커지게 생성)
# 0: 평균, 15: 표준편차
y = 10 * x + np.random.normal(0, 15, 30) # 정규 분포

print(f'기온 데이터:\n {x}')
print(f'아이스크림 판매량: \n {y}')

# 공분산과 상관계수 계산
print('공분산 행렬')
print(np.cov(x, y))
cov = np.cov(x, y)[0, 1]
corr = np.corrcoef(x, y)[0, 1]

print(f'공분산: {cov:.2f}')
print(f'상관계수: {corr:.2f}')


plt.scatter(x, y, color='tomato', edgecolor='k')
plt.xlabel('평균 기온(T)')
plt.ylabel('아이스크림 판매량(개)')
plt.title(f'공분산: {cov:.1f}, 상관계수: {corr:.2f}')
plt.grid()
plt.show()


import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib

def least_squares_visualization():
    '''
    최소제곱법 시각적 설명
    '''
    np.random.seed(42)
    x = np.array([1, 2, 3, 4, 5])
    y = np.array([2, 4, 5, 4, 5])

    # 여러 기울기로 직선 그리기
    slopes = [0.5, 0.8, 1.0, 1.2]
    colors = ['red', 'blue', 'green', 'tomato']

    plt.figure(figsize=(10, 6))

    for i, (slope, color) in enumerate(zip(slopes, colors)):
        plt.subplot(2, 2, i+1)
        # 예측값 계산
        y_pred = slope * x + 1

        # 잔차 시각화
        for i in range(len(x)):
            plt.plot([x[j], x[j]], [y[j], y_pred[j]])

        plt.scatter(x, y, color='black', s= 50)
        plt.plot(x, y_pred, color=color, linewidth=2,
                 label=f'기울기={slope}')
        # SSE, SST 계산