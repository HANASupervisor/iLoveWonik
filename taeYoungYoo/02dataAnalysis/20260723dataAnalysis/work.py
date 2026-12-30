import numpy as np
import matplotlib.pyplot as plt

student_name = ['김철수', '이영희', '박민수', '최지연']
class_name = ['수학', '영어', '과학', '사회']
score_data = [[90, 85, 78, 92],
              [76, 80, 79, 85],
              [88, 92, 91, 86],
              [70, 75, 80, 85]]

student_name = np.array(student_name)
score_data = np.array(score_data)

print(student_name)
print(score_data)

# 과목별 평균을 계산하고 가장 평균이 높은 과목을 화면에 출력
max_score = 0
max_score_class = ''

for idx in range(len(class_name)):
    print(f'{class_name[idx]}: {np.mean(score_data, axis=0)[idx]}점')

    if max_score < np.mean(score_data, axis=0)[idx]:
        max_score = np.mean(score_data, axis=0)[idx]
        max_score_class = class_name[idx]

print(f'평균이 가장 높은 과목: {max_score_class} ({max_score}점)')


# 학생별 총점과 평균을 계산하고 총점이 가장 높은 학생의 이름 및 총점 출력
max_score = 0
max_score_student = ''
max_mean = 0

for idx in range(len(class_name)):
    print(f'{student_name[idx]}: 총점 {score_data.sum(axis=1)[idx]}점, 평균 {round(float(score_data.mean(axis=1)[idx]),1)}점')

    if max_score < score_data.sum(axis=1)[idx]:
            max_score = score_data.sum(axis=1)[idx]
            max_score_student = student_name[idx]
            max_mean = round(float(score_data.mean(axis=1)[idx]),1)

print(f'1등 학생: {max_score_student} (총점: {max_score}점, 평균: {max_mean}점)')


# 각 과목별 80점 이상인 점수 찾기(Boolean indexing)
score_boolean = score_data >= 80
print('80점 이상 과목 :')
print(score_boolean)


# 학생별 80점 이상인 과목의 수 출력
for idx in range(len(student_name)):
    print(f'{student_name[idx]}: {score_boolean.sum(axis = 1)[idx]}과목')

# 모든 과목의 점수가 80점 이상인 학생 출력 및 수학 과목이 90점인 학생 이름 출력
for bool_list_idx in range(len(score_boolean)):
    if score_boolean[bool_list_idx].sum() == len(class_name):
        print(f'모든 과목이 80점 이상인 학생: {student_name[bool_list_idx]}')


# 컴파일러 억까
for bool_list_idx in range(len(student_name)):
    if score_data[bool_list_idx][0] >= 90:
        print(f'수학 90점 이상: {student_name[bool_list_idx]}')


# 전체 점수 통계(전체 평균, 최고점수, 최저점수, 표준편차 계산)
print(f'전체 평균: {round(score_data.mean(),1)}점')
print(f'최고 점수: {score_data.max()}점')
print(f'최저 점수: {score_data.min()}점')
print(f'표준편차: {round(np.std(score_data) ,1)}점')


# 학생 별 최고/최저 점수 과목 출력
print('=== 학생별 최고/최저 과목 ===')
for student_idx in range(len(student_name)):
    max_class_naming = ''
    min_class_naming = ''
    max_score = 0
    min_score = 100
    for score_idx in range(len(score_data[student_idx])):
        if max_score < score_data[student_idx][score_idx]:
            max_score = score_data[student_idx][score_idx]
            max_class_naming = class_name[score_idx]
        if min_score > score_data[student_idx][score_idx]:
            min_score = score_data[student_idx][score_idx]
            min_class_naming = class_name[score_idx]

    print(f'{student_name[student_idx]}')
    print(f'최고 점수: {max_class_naming} {max_score}점')
    print(f'최저 점수: {min_class_naming} {min_score}점')


# 과목별 점수 분포 출력(최고 점수, 최저 점수, 점수 차이(최고점수-최저점수)
print(score_data.max(axis=0))
print(score_data.min(axis=0))

for classing in range(len(class_name)):
    print(f'{class_name[classing]}: 최고: {score_data.max(axis=0)[classing]}점, 최저: {score_data.min(axis=0)[classing]}점, 점수 차이: {score_data.max(axis=0)[classing] - score_data.min(axis=0)[classing]}점')


