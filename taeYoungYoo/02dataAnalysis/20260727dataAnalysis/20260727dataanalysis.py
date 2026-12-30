import pandas as pd
import numpy as np

# DataFrame의 출력을 소수점 이하 3자리로 제한
# numpy version
pd.set_option('display.precision', 3)

df = pd.read_csv('scores.csv', index_col='student')
print(df.head())

# 10명의 영어 점수를 scores_eng 배열에 저장
scores_eng = np.array(df['english'])[:10]
print(scores_eng)



# 데이터 프레임 scores_df 생성
# pandas version
index_labels = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
scores_df = pd.DataFrame({'score': scores_eng}, index=index_labels)

scores_df.index.name = 'student'

print(scores_df)


# 평균값을 구하는 로직
print(sum(scores_eng) / len(scores_eng))


# numpy의 mean()
print(np.mean(scores_eng))

# DataFrame 의 mean()
print(scores_df.mean())


# 중앙값 구하는 로직 (파이썬 사용)
sorted_scores = np.sort(scores_eng)
print(f'sorted_scores: {sorted_scores}')

n = len(sorted_scores)
if n % 2 ==0:
    m0 = sorted_scores[n // 2 - 1]
    m1 = sorted_scores[n // 2]
    median = (m0 + m1) / 2
else:
    median = sorted_scores[n // 2 - 1]

print(f'median: {median}')


# numpy의 median() 함수 사용
print(f'np.median(): {np.median(scores_eng)}')


# 
import numpy as np
from scipy import stats
a = np.array([1, 1, 2, 3, 3, 3, 3, 4, 4, 5])
mode_result = stats.mode(a)
print(f'최빈값: {mode_result.mode}')
print(f'최빈값 빈도수: {mode_result.count}')

# 10명의 영어 점수 중 최빈값 및 빈도수
result = stats.mode(scores_eng)
print(f'최빈값: {result.mode}, 빈도수: {result.count}')

# numpy의 unique 메서드 사용
# np.unique(data, return_counts=True)
# numpy 에서 바로하는게 좋은 set에서하면 자료구조를 바꿨다 오는거라 조금 아쉽다고 하심
values, counts = np.unique(scores_eng, return_counts=True)

print(f'values: {values}')
print(f'counts: {counts}')

index = np.argmax(counts)

print(f'최빈값: {values[index]}')

# DataFrame, Series으,ㅣ mode() 메서드 사용
# 최빈값 계산
print(scores_df.mode().values)
print(scores_df.value_counts())

# 편차: 각 데이터가 평균으로부터 떨어져 있는 정도
# 각 학생의 성적 편차
mean_value = np.mean(scores_eng)
deviation = scores_eng - mean_value
print(f'평균: {mean_value}')
print(f'편차: {deviation}')

summary_df = scores_df.copy()
summary_df['deviation'] = deviation

print(summary_df)
print(summary_df.mean())

# 편차 확인 
# 영어 점수와 평균값과의 차이
# 10명의 편차값을 통해 데이터를 비교하기어려움
import matplotlib.pyplot as plt

plt.bar(scores_eng, 100, width=0.2)
plt.bar(mean_value, 100, width=0.2)
plt.show()

print(f'편차 평균: {np.mean(deviation)}')

var1 = np.mean(deviation ** 2)
print(var1)

# numpy의 var() 사용
var2 = np.var(scores_eng)
print(var2)

print(scores_df.var(ddof=0)) # degree of freedom
print(scores_df.var())

# 전체 데이터(모집단) 준비
import numpy as np

# [1] 전체 데이터(모집단) 준비
# 평균이 50, 표준편차가 10(분산은 100)인 데이터 10만개 생성
population = np.random.normal(loc=50, scale=10, size=100000) # 평균 50, 표준편차 10인 정규분포에서 10만개 추출

# 실제 모집단의 분산(약 100)
print(np.var(population))

# [2] 시뮬레이션 설정
sample_size = 5 # 표본의 크기를 5개로 아주 작게 설정
num_experiments = 10000 # 실험을 1만번 반복

biased_vars = [] # n으로 나눈 표본분산을 저장(과소 추정)
unbiased_vars = [] # n-1으로 나눈 표본분산을 저장(보정됨)

# [3] 추출및 분산 계산 반복
for _ in range(num_experiments): # 10000번 반복
    # 모집단에서 5개의 표본을 무작위 추출
    sample = np.random.choice(population, size=sample_size)

    # 방법 A: 표본 크기(n=5)로 나누기 (Numpy 기본값, ddof=0)
    var_n = np.var(sample, ddof=0)
    biased_vars.append(var_n)

    # 방법 B: 표본에서 1을 뺀값으로 나누기 (ddof=1)
    var_n_minus_1 = np.var(sample, ddof=1)
    unbiased_vars.append(var_n_minus_1)


# [4] 결과 비교 분석
print('--- [2] 1만번의 표본 추출결과 (표본 크기: 5) ---')
print(f"n으로 나눈 분산들의 평균 : {np.mean(biased_vars):.2f} (실제보다 작음)")
print(f'n-1로 나눈 분산들의 평균 (보정): {np.mean(unbiased_vars):.2f} (실제 분산보다 조금 더 큼)')

# numpy를 이용한 표준편차 계산: np.std(array)
var1 = np.var(scores_eng) # 분산
std_dev1 = np.sqrt(var1)
print(f'표준편차: {std_dev1:.3f}')

# numpy의 std() 메서드 사용
std_dev2 = np.std(scores_eng)
print(f'표준편차: {std_dev2:.3f}')

# np.percentile(array, percentage): array에서 주어진 백분위수(percentage) 계산
scores_Q1 = np.percentile(scores_eng, 25)
scores_Q2 = np.percentile(scores_eng, 50)
scores_Q3 = np.percentile(scores_eng, 75)

print(f'제 1사분위수: {scores_Q1}, 제 2사분위수: {scores_Q2}, 제3사분위수: {scores_Q3}')

# 사분위수 범위
scores_IQR = scores_Q3 - scores_Q1
print(scores_IQR) # 사분위수 범위
print(scores_Q2) # 중앙값

# pandas의 describe() 사용: 요약 정보 확인
desc = scores_df.describe()
print(desc)
print(desc.loc['25%'].values[0])
print(desc.loc['50%'].values[0])
print(desc.loc['75%'].values[0])


# 사분위수, 백분위수 계산 및 박스 플롯 시각화
import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib

# 데이터 예시(시험 점수)
scores1 = np.array([45, 52, 58, 62, 65, 68, 72, 
                    75, 78, 82, 85, 88, 91, 94, 98])

# 3. 수치 요약: 최솟값, 01, 중앙값, 03, 최댓값
min_val = np.min(scores1)
q1 = np.percentile(scores1, 25)
median = np.median(scores1)
q3 = np.percentile(scores1, 75)
max_val = np.max(scores1)
iqr = q3 - q1

print('=== 5-수치 요약 ===')
print(f'최소값: {min_val}')
print(f'Q1(25%): {q1}')
print(f'중앙값: {median}')
print(f'Q3(75%) {q3}')
print(f'최대값: {max_val}')


# 다양한 백분위수 계산
percentiles = [10, 25, 50, 75, 90, 95, 100]
print('\n=== 백분위수 ===')

for p in percentiles:
    val = np.percentile(scores1, p)
    print(f'{p}번째 백분위수: {val:.2f}')


print('IQR', iqr)
print('Q3+1.5IQR:', q3 +(1.5*iqr))
print('Q3-1.5IQR:', q3 -(1.5*iqr))

# 수평 박스플롯
plt.boxplot(scores1, vert=False)
plt.title('시험 점수 수평 박스플롯')
plt.xlabel('점수')
plt.show()


# 
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
import koreanize_matplotlib

np.random.seed(42)
# 원본 데이터 생성 (학생 200명): 키: 평균 170cm 표준편차 8cm
heights = np.random.normal(loc = 170, scale=8, size=200)

# 연봉 평균 5000만원, 표준편차 1500만원
salaries = np.random.normal(loc=50000000, scale=15000000, size=200)

# 두 데이터를 하나의 2차원 표(행렬) 형태로 합치기
# 형태: [[키1, 연봉1], [키2, 연봉2], ...]: StandardScaler()는 2차원 데이터만 입력 받음
original_data = np.column_stack((heights, salaries))

# 2. 표준화(standardization) 적용
scaler = StandardScaler()
# fit_transform: 평균과 표준편차를 계산(fit)하고, 동시에 변환(transform)까지 수행
standardized_data = scaler.fit_transform(original_data)

# 표준화된 데이터 분리 (시각화를 위해)
scaled_heights = standardized_data[:, 0]
scaled_salaries = standardized_data[:, 1]


# 3. 시각화 비교 (1행 3열 레이아웃)
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# 1. 원본 데이터 박스플롯
axes[0].boxplot(original_data, tick_labels=['키(cm)', '연봉(KRW)'])
axes[0].set_title('1. 원본 데이터 범위(키와 연봉)', fontsize=13)
axes[0].set_ylabel('Value')

# 2. 표준화 후 박스플롯 (공평해진 덩치)
axes[1].boxplot(standardized_data, tick_labels=['표준화된 키', '표준화된 연봉'])
axes[1].set_title('2. 표준화된 데이터 범위', fontsize=13)
axes[1].set_ylabel('Standardized Value (Mean=0, Std=1)')
axes[1].axhline(0, color='red', linestyle='--', alpha=0.5)  # 평균 0 기준선

# 3. 표준화 후 히스토그램
# 두 데이터 모두 평균이 0, 표준편차가 1인 동일한 척도로 변환되어 겹쳐서 비교됨.
axes[2].hist(
    scaled_heights,
    bins=30,
    color='lightgreen',
    edgecolor='black',
    alpha=0.7,
    label='Standardized Height'
)

axes[2].hist(
    scaled_salaries,
    bins=30,
    color='salmon',
    edgecolor='black',
    alpha=0.7,
    label='Standardized Salary'
)

axes[2].set_title('3. 표준화된 데이터 히스토그램', fontsize=13)
axes[2].set_xlabel('Standardized Value (Z-score)')
axes[2].set_ylabel('Frequency')
axes[2].legend()

# 전체 그래프 간격 조절
plt.tight_layout()
plt.show()


# 이항 분포를 따르는 난수 생성
# np.random.binomial(n, p, size)
import numpy as np
import matplotlib.pyplot as plt

# 10번의 동전 던지기, 앞면(성공) 확률: 0.5, 샘플: 1세트(10회)
sample = np.random.binomial(n=10, p=0.5)
print(f"10회 시행 중 성공 횟수: {sample}")

# 100번 동전 던지기, 앞면 확률: 0.5, 샘플: 10세트(100번 x 10)
samples = np.random.binomial(n=100, p=0.5, size=10)
print(f'10개 세트 값: {samples}')

plt.hist(samples, bins=10, density=True)
plt.xlabel('성공 횟수')
plt.ylabel('비율')
plt.title('이항분포 실험 히스토그램')
plt.show()


import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sample = np.random.poisson(lam=2.5, size=(2, 3))
print(sample)

# 평균 3회 발생, 1000개 샘플 생성
data2 = np.random.poisson(lam=3, size=1000)

sns.histplot(data2, bins=range(0, max(data2)+2), kde=True)
plt.xlabel('사건 발생 횟수')
plt.ylabel('빈도')
plt.title('포아송 분포(λ=3)')
plt.show()


import numpy as np
np.set_printoptions(precision=3, suppress=True)

a = np.random.rand(2, 3)
print('np.random.rand(2, 3)')
print(a)
print()

# np.random.uniform(): (2x3 크기 배열 생성)
b = np.random.uniform(5, 10, (2, 3)) # 0과 1사이에서 랜덤한 값을 추출한다.
print('np.random.uniform(5, 10, (2, 3))')
print(b)

# 연속형 확률 분포: 균등 분포 예제
import numpy as np
import matplotlib.pyplot as plt

# rand() 사용
plt.figure(figsize=(12, 4))

# rand 사용
plt.subplot(1, 2, 1)
data1 = np.random.rand(1000)
plt.title('random.rand() 사용')
plt.hist(data1, bins=10)

# uniform() 사용
plt.subplot(1, 2, 2)
data2 = np.random.uniform(1, 10, 100000)
# 100000개의 data를 100개 구간으로 분포
plt.hist(data2, bins=100)
plt.xticks(range(1, 11))
plt.title('random.uniform(1, 10) 사용')
plt.show()


# 정규분포
# 평균을 중심으로 대칭적으로 퍼지는 종모양의 연속 확률 분포
# 
import numpy as np
import matplotlib.pyplot as plt

mean = 0
std = 1
a = np.random.normal(mean, std, (2, 3)) # 표준 정규 분포
print(a)

data = np.random.normal(mean, std, 10000)
plt.hist(data, bins=100)
plt.show()


# 지수 분포
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 평균 2분마다 전화가 걸려오는 상황, 1000개의 샘플
data = np.random.exponential(scale=2, size=1000)
print(data)

sns.histplot(data, bins=30, kde=True, color='orange', edgecolor='black')
plt.title(f'Exponential Distribution (Scale={2})')
plt.xlabel('값')
plt.ylabel('빈도')
plt.grid(True)
plt.show()

# np.random.choice(a, size=None, replace=True, p=None)
# a: 1차원 배열 또는 정수(n: 0 ~ n-1)
# size: 표본 개수
# replace: True(복원 추출) False(비복원 추출)
# p: 각 원소가 선택될 확률
population = np.arange(1, 11) # 1부터 10까지

# 단순 무작위 표본: replace=False(중복 불가)
np.random.seed(123)
simple_sample = np.random.choice(population, size=10, replace=False)
print('비복원 추출:', simple_sample)

# 복원 추출: replace=True(중복 가능)
with_replacement = np.random.choice(population, size=10, replace=True)
print('복원 추출:', with_replacement)


# 표본 추출(sampling)
sample = np.arange(1, 101)
weights = np.linspace(0.5, 2.0, 100) # 뒤쪽 숫자에 더 높은 가중치
p_array = weights/np.sum(weights)
print(f'가중치 합: {np.sum(p_array)}')

weighted_sample = np.random.choice(sample, size=10, p=weights/np.sum(weights))

print('가중 표본:', weighted_sample)


# 배열 섞기
shuffled = sample.copy()
np.random.shuffle(shuffled)
print('가중 표본:', weighted_sample)

# 배열 섞기
shuffled = sample.copy()
np.random.shuffle(shuffled)
print('셔플 10개:', shuffled[:10])

arr = np.random.sample(5)
print(f'sample(5): {arr}')

arr = np.random.sample((2, 3))
print(f'sample(2, 3): \n {arr}')

arr = np.random.randint(1, 10, size = 4)
print(f'randint(): {arr}')