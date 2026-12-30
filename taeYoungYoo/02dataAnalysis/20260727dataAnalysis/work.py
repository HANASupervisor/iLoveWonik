# n 1) 50명 학생의 키와 몸무게를 아래와 같이 정규 분포로 랜덤하게 생성
# ü 키(cm): 평균 165cm, 표준 편차: 8로 설정한 정규 확률 분포
# ü 몸무게(kg): 평균 55kg, 표준 편차: 10으로 설정한 정규 확률 분포
# ü 키와 몸무게의 범위 화면 출력(소수점 1째자리까지)
# 실행 결과
# === 학생 키/몸무게 데이터 분석 ===
# 데이터 개수: 50명
# 키 범위: 142.6 ~ 184.1 cm
# 몸무게 범위: 44.4 ~ 65.4 kg
import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib


np.random.seed(42)
student_height = np.random.normal(loc=165, scale=8, size=50)
student_weight = np.random.normal(loc=55, scale=10, size=50)
print('=== 학생 키/몸무게 데이터 분석 ===')
print(f'데이터 개수: {len(student_weight)}명')
print(f'키 범위: {round(min(student_height), 1)} ~ {round(max(student_height), 1)} cm')
print(f'몸무게 범위: {round(min(student_weight), 1)} ~ {round(max(student_weight), 1)} kg')


# 2) 키와 몸무게의 기술 통계 계산
# ü 키의 평균, 중앙값, 표준편차, 최소값, 최대값
# ü 몸무게의 평균, 중앙값, 표준편차, 최소값, 최대값
# ü 키와 몸무게 데이터의 백분위수(25, 50, 75)를 구하고 boxplot 그리기
print('=== 키 통계 ===')
print(f'평균: {round(np.mean(student_height), 1)} cm')
print(f'중앙값: {round(np.median(student_height), 1)} cm')
print(f'표준편차: {round(np.std(student_height) ,1)} cm')
print(f'최소값: {round(np.min(student_height), 1)} cm')
print(f'최대값: {round(np.max(student_height), 1)} cm')


print('=== 몸무게 통계 ===')
print(f'평균: {round(np.mean(student_weight), 1)} kg')
print(f'중앙값: {round(np.median(student_weight), 1)} kg')
print(f'표준편차: {round(np.std(student_weight) ,1)} kg')
print(f'최소값: {round(np.min(student_weight), 1)} kg')
print(f'최대값: {round(np.max(student_weight), 1)} kg')


Q1 = round(np.percentile(student_height, 25) ,1)
Q2 = round(np.percentile(student_height, 50) ,1)
Q3 = round(np.percentile(student_height, 75), 1)
height_quantile = [Q1.tolist(), Q2.tolist(), Q3.tolist()]
print(f'키 사분위수: {height_quantile}')


Q1 = round(np.percentile(student_weight, 25) ,1)
Q2 = round(np.percentile(student_weight, 50) ,1)
Q3 = round(np.percentile(student_weight, 75), 1)
weight_quantile = [Q1.tolist(), Q2.tolist(), Q3.tolist()]
print(f'몸무게 사분위수: {weight_quantile}')



plt.subplot(1, 2, 1)
plt.boxplot(student_height)
plt.title('키(cm) 박스플롯')

plt.subplot(1, 2, 2)
plt.boxplot(student_weight)
plt.title('몸무게(kg) 박스플롯')
plt.show()


plt.scatter(student_height, student_weight, color='red', edgecolors='black')
plt.show()



def calculate_bmi(student_height, student_weight):
    bmi_list = []
    bmi_status_list = []
    for idx in range(len(student_weight)):
        bmi = student_weight[idx] / (student_height[idx]/100) ** 2
        bmi_list.append(bmi)
        if bmi < 18.5:
            bmi_status_list.append('저체중')
        elif bmi < 25:
            bmi_status_list.append('정상입니다.')
        elif bmi < 30:
            bmi_status_list.append('과체중')
        else:
            bmi_status_list.append('비만')

    bmi_mean = np.mean(np.array(bmi_list))
    bmi_std = np.std(np.array(bmi_list))

    return round(bmi_mean, 1).tolist(), round(bmi_std, 1), bmi_status_list


bmi_mean, bmi_std, bmi_status_list = calculate_bmi(student_height, student_weight)
print(f'BMI 평균: {bmi_mean}')
print(f'BMI 표준편차: {bmi_std}')
print()

# 
print('BMI 분류:')
count_list = [0] * 4
for bmi_status in bmi_status_list:
    if bmi_status == '저체중':
        count_list[0] += 1
    elif bmi_status =='정상입니다.':
        count_list[1] += 1
    elif bmi_status =='과체중':
        count_list[2] += 1
    else:
        count_list[3] += 1


for jdx in range(len(count_list)):
    if jdx ==0:
        print(f'저체중 (18.5 미만): {count_list[jdx]} 명')
    elif jdx ==  1:
        print(f'정상 (18.5 이상-25 미만): {count_list[jdx]} 명')
    elif jdx == 2:
        print(f'과체중 (25 이상-30 미만): {count_list[jdx]} 명')
    else:
        print(f'비만 (30 이상): {count_list[jdx]} 명')

