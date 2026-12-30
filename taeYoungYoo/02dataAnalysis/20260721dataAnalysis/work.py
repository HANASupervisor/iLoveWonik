## 1번문제
import csv
import matplotlib.pyplot as plt
import re

def summation(*args):
    summation = 0
    for arg in args:
        summation += arg
    return summation

f = open('gender.csv', encoding='euc_kr')
data = csv.reader(f)
header = next(data)
man_city_list = []
woman_city_list = []

man_conclusion_list = []
woman_conclusion_list = []

for row in data:
    if '대구광역시' in row[0]:
        str_list = re.split('[()]', row[0])
        row[0] = str_list[0].strip()
        man_city_list.append({row[0]: row[106:207]})
        woman_city_list.append({row[0]: row[209:310]})


# 순회하면서 찾아
for city_idx in range(len(man_city_list)):
    summation_num = 0
    for key, values in man_city_list[city_idx].items():
        # 천의자리에 , 들어간거 제거
        for value in values:
            summation_num += int(value.replace(',', ''))
    man_conclusion_list.append([key, summation_num])
        

for city_idx in range(len(woman_city_list)):
    summation_num = 0
    for key, values in woman_city_list[city_idx].items():
        # 천의자리에 , 들어간거 제거
        for value in values:
            summation_num += int(value.replace(',', ''))
    woman_conclusion_list.append([summation_num])

final_list = []
for man, woman in zip(man_conclusion_list, woman_conclusion_list):
    city_name = man[0]
    man_num = man[1]
    woman_num = woman[0]
    final_list.append([city_name, man_num, woman_num])

print(final_list)


plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False
fig, axes = plt.subplots(2, 5, figsize=(18, 8))
axes = axes.flatten()

for idx, city_data in enumerate(final_list):
    city, man_population, woman_population = city_data

    axes[idx].pie([man_population, woman_population],
                  labels=['남자', '여자'],
                  autopct='%.1f%%',
                  startangle=90)
    
    axes[idx].set_title(city + ' 구/군별 남녀 인구비율')

fig.suptitle(
    '대구광역시 구/군별 남녀 인구 비율',
    fontsize=20,
    fontweight='bold'
)
plt.tight_layout()
plt.show()



## 2번문제
import csv

f = open('age.csv', encoding='euc_kr')
data = csv.reader(f)
header = next(data)

conclusion_list = []
for row in data:
    str_split = re.split('[()]', row[0])
    row[0] = str_split[0].strip()
    youth_num = 0
    old_num = 0
    city_name = row[0]
    youth_list = row[3:18]
    old_list = row[68:104]

    # 어린사람 합구하기
    for num1 in youth_list:
        youth_num += int(num1.replace(',', ''))

    # 나이든 사람 합구하기
    for num2 in old_list:
        old_num += int(num2.replace(',', ''))

    # 고령지수 비율계산
    if youth_num != 0:
        old_exp = (old_num/youth_num) * 100 
    else:
        old_exp = 0
       
    if len(conclusion_list) == 0:
        conclusion_list.append([city_name, youth_num, old_num, old_exp])
    else:
        if conclusion_list[0][3] < old_exp:
            conclusion_list[0] = [
                city_name,
                youth_num,
                old_num,
                old_exp
            ]

print(conclusion_list)

plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

city_name = conclusion_list[0][0]
youth_num = conclusion_list[0][1]
old_num = conclusion_list[0][2]
old_exp = conclusion_list[0][3]

print(
    f'{city_name} 고령인구: {old_num:,}명, '
    f'유소년인구: {youth_num:,}명, '
    f'노령화지수: {old_exp:.1f}%'
)

plt.figure(figsize=(8, 6))

plt.pie(
    [youth_num, old_num],
    labels=['유소년 인구', '고령인구'],
    autopct='%.1f%%',
    colors=['#A6CEE3', '#1F78B4'],
    startangle=90
)

plt.title(
    f'{city_name}\n'
    f'고령인구와 유소년 인구 비율'
)

plt.legend(
    ['유소년 인구', '고령인구'],
    loc='upper right'
)

plt.tight_layout()
plt.show()

# print(conclusion_list)