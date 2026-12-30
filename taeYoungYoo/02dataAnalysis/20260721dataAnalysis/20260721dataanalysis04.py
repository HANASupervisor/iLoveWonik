# #################### 노령화 지수 계산 예제 ########################
# import csv
# import matplotlib.pyplot as plt
# import koreanize_matplotlib

# def draw_pie_chart(city, population_list, label_list):
#     plt.pie(population_list, labels=label_list, autopct='%.1f%%',
#             startangle=90, colors=plt.cm.Pastel1.colors, textprops={'fontsize':8})
#     plt.legend(loc=1)
#     plt.title(city + '고령화 지수')
#     plt.show()


# def get_age_population(row, start_age, end_age):
#     '''
#     age.csv 파일에서 나이를 이용한 인구수 구하기
#     - 나이를 해당 인덱스로 변환: 인덱스=나이 + 3
#     '''
#     population = 0
#     start_index = start_age + 3
#     end_index = end_age + 3

#     for num in row[start_index: end_index+1]:
#         # , 제거
#         num = num.replace(',', '')
#         num = int(num)
#         population += num

#     return population


# def get_aging_population(city):
#     youth_range = (0, 14) # 0~14세까지
#     old_range = (65, 100) # 65~1~100세까지
#     old_population = 0
#     youth_population = 0
#     label_list = ['유소년 인구', '고령인구']

#     f = open('age.csv', encoding='euc_kr')
#     data = csv.reader(f)
#     next(data)

#     for row in data:
#         if city in row[0]:
#             youth_population = get_age_population(row, youth_range[0], youth_range[1])
#             old_population = get_age_population(row, old_range[0], old_range[1])
#             break

#     aging_rate = round((old_population*100)/youth_population, 1)

#     print(f'{city} 고령인구: {old_population:,} 명, \
#           유소년 인구: {youth_population:,}명, \
#           노령화 지수: {aging_rate}%')
    
#     draw_pie_chart(city, [youth_population, old_population], label_list)

# city = input('노령화 지수를 분석할 도시 이름:')
# get_aging_population(city)


# ################## gender.csv 헤더 정보 출력 #################
# import csv

# f = open('gender.csv', encoding='euc_kr')
# data = csv.reader(f)
# header = next(data)

# for i in range(len(header)):
#     print(f'{i}: {header[i]}', end=', ')

#     if i % 5 ==0:
#         print()

# f.close()

# import csv
# import matplotlib.pyplot as plt
# import koreanize_matplotlib

# def print_population(population):
#     '''
#     특정 지역의 인구 현황을 화면에 출력함
#     '''
#     for i in range(len(population)):
#         print(f'{i}세: {population}명', end=' ')
#         if (i + 1) % 10 ==0:
#             print()
#     print()


# def draw_gender_population(title, male_num_list, female_num_list):
#     # barh(y축 범위, data)
#     plt.barh(range(len(male_num_list)), male_num_list, label='남성')
#     plt.barh(range(len(female_num_list)), female_num_list, label='여성')
#     plt.rcParams['axes.unicode_minus'] = False
#     plt.title(title+ '성별 인구 비율')
#     plt.legend()
#     plt.show()


# def calculate_population():
#     f = open('gender.csv', encoding='euc_kr')
#     data = csv.reader(f)
#     male_num_list = []
#     female_num_list = []

#     district = input('시군구 이름을 입력하세요')
#     for row in data:
#         if district in row[0]:
#             for male in row[106:207]: # 남성 연령별 인구수 구간
#                 male = male.replace(',', '')
#                 male_num_list.append(-int(male))

#             for female in row[209:310]: # 남성 연령별 인구수 구간
#                 female = female.replace(',', '')
#                 female_num_list.append(int(female))
#             break

#     f.close()

#     print(f'남성 총 인구수: {sum(male_num_list):,}')
#     print_population(male_num_list)
#     print('-'*50)
#     print(f'여성 총 인구수: {sum(female_num_list):,}')
#     print_population(female_num_list)
#     draw_gender_population(district, male_num_list, female_num_list)

# calculate_population()




###### 서울특별시 및 5대 광역시 연령대별 남녀 인구수 비교
import csv
import matplotlib.pyplot as plt
import platform
import koreanize_matplotlib


f = open('gender.csv', encoding='euc_kr')
data = csv.reader(f)
city_list = ['서울특별시', '부산광역시', '대구광역시', '인천광역시', '광주광역시', '대전광역시']

for city in city_list:
    male_list = []
    female_list = []
    for row in data:
        if city in row[0]:
            for i in range(106, 207):
                male_list.append(row[i].replace(',', ''))
                female_list.append(row[i+ 103].replace(',', ''))
            break

    color = ['cornflowerblue', 'tomato']
    plt.plot(male_list, label='남성', color=color[0])
    plt.plot(female_list, label='여성', color=color[1])
    plt.title(city + '남녀 인구수 비교')
    plt.xlabel('나이')
    plt.ylabel('인구수')
    plt.legend()
    plt.savefig('img/' + city + '.png', dpi= 300)
    plt.close();
    print(f'{city}.png 파일 저장완료')



## 제주도의 연령대별 성별 비율 산점도
import csv
import matplotlib.pyplot as plt
import platform
import math
import koreanize_matplotlib

def draw_scatter(city, male_list, female_list, bubble_size_list):
    plt.scatter(male_list, female_list, s=bubble_size_list, c=range(101), alpha=0.5, cmap='jet')
    plt.colorbar()
    plt.plot(range(max(male_list)), range(max(male_list)), 'g--')
    plt.title(city+' 지역의 남녀 인구수 비교')
    plt.xlabel('남성 인구 수')
    plt.ylabel('여성 인구 수')
    plt.show()




def calculate_population():
    f = open('gender.csv', encoding='euc_kr')
    data = csv.reader(f)

    male_list = []
    female_list = []
    bubble_size_list = []

    city = input('찾고 싶은 지역의 이름을 입력하세요: ')

    for row in data:
        if city in row[0]:
            for i in range(106, 207):
                male_num = int(row[i].replace(',', ''))
                female_num = int(row[i + 103].replace(',', ''))

                # 버블의 사이즈 조절
                bubble_size_list.append(math.sqrt(male_num + female_num))

                # bubble_size_list.append(
                #     math.log(
                #         pow(male_num, 2) + pow(female_num, 2)
                #     )
                # )

                male_list.append(male_num)
                female_list.append(female_num)

            break

    f.close()

    print(f'[여성 인구]: {female_list}')
    print(f'[남성 인구]: {male_list}')

    draw_scatter(
        city,
        male_list,
        female_list,
        bubble_size_list
    )


calculate_population()