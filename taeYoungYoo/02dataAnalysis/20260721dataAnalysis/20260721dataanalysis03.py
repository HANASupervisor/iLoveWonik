import csv

f = open('age.csv', encoding='euc-kr')
data =csv.reader(f)

header = next(data) # 헤더정보 건너뜀

print(data)

# row[0]: 행정구역
for row in data:
    if '산격3동' in row[0]: # '산격3동'이 포함된 자료만 출력
        print(row)


f.close()



########################### 인구수 출력 ##################################
import csv

f = open('age.csv', encoding='euc-kr')
data =csv.reader(f)

header = next(data) # 헤더정보 건너뜀

print(data)

result =[]
# row[0]: 행정구역
for row in data:
    if '산격3동' in row[0]: # '산격3동'이 포함된 자료만 출력
        for data in row[3:]:
            result.append(data)

print(result)
f.close()

###################################################################
import csv
import matplotlib.pyplot as plt
import re
import koreanize_matplotlib

f = open('age.csv', encoding='euc-kr')
data = csv.reader(f)
result =[]
city = ''
for row in data:
    if '산격3' in row[0]:
        str_list = re.split('[()]', row[0])
        print(str_list)
        city = str_list[0]
        for city_data in row[3:]: # 0세부터 100세 이상까지 데이터
            city_data = city_data.replace(',', '')
            result.append(int(city_data)) # 숫자로 변환

f.close()
print(result)
plt.title(f'{city} 인구현황')
plt.xlabel('나이')
plt.ylabel('인구수')
plt.plot(result)
plt.show()

########################### 인구 구조 그래프 함수 구현 #########################
import csv
import matplotlib.pyplot as plt
import re
import koreanize_matplotlib

def parse_district_name(city):
    city_name = re.split('[()]', city)
    return city_name[0]


def print_population(population):
    for i in range(len(population)):
        print(f'{i}{population[i]}명', end=' ')
        if (i + 1) % 10 == 0:
            print()
    print()


def draw_population(city_name, population_list):
    plt.title(f'{city_name} 인구현황')
    plt.xlabel('나이')
    plt.ylabel('인구수')
    plt.bar(range(101), population_list)
    plt.xticks(range(0, 101, 10))
    plt.show()


def get_population(city):
    f = open('age.csv', encoding='euc_kr')
    data = csv.reader(f)
    next(data) # 헤더정보 건너뜀

    population_list = []
    full_district_name = ''
    for row in data:
        if city in row[0]:
            full_district_name = parse_district_name(row[0]) # (시 구 동) 이름만 분리: 지역 번호 제거
            for row_data in row[3:]:
                row_data = row_data.replace(',', '') # 천 단위 콤마 제거
                population_list.append(int(row_data))
            break

    f.close()
    print_population(population_list)
    draw_population(full_district_name, population_list) # 작성한 함수 호출

city = input('알고싶은 지역을 입력해주세요')
get_population(city)


###################################### 투표 가능 인구비율 분석 ######################################
import csv
import re
import matplotlib.pyplot as plt
import koreanize_matplotlib

def parse_city_name(city):
    '''
    행정구역명에서 도시 이름 분리(코드 번호 제거)
    '''
    city_name = re.split('[()]', city)
    return city_name[0]


def draw_piechart(city_name, city_population, voting_population):
    '''
    전체 인구수 대비 투표 가능 인구의 파이차트 작성
    '''
    non_voting_population = city_population - voting_population
    population = [non_voting_population, voting_population]
    color=['tomato', 'royalblue']
    plt.pie(population, labels=['18세 미만', '투표가능인구'], autopct='%.1f%%', colors=color, startangle=90)

    plt.legend()
    plt.title(city_name +' 투표 가능 인구 비율')
    plt.show()


# 투표 가능 인구 비율분석
def get_voting_population(city):
    f = open('age.csv', encoding='euc_kr')
    data = csv.reader(f)
    header = next(data)

    city_name = ''
    city_population = 0
    voting_population = 0
    for row in data:
        if city in row[0]:
            city_population = row[1]
            # 도시 전체 인구수에서 천단위 콤마제거
            city_population = city_population.replace(',', '')
            city_population = int(city_population)

            # (시 구 동) 이름만 분리: 지역번호 제거
            city_name = parse_city_name(row[0])
            for row_data in row[21:]: # 18세 이상
                row_data = row_data.replace(',', '')
                voting_num = int(row_data)
                # 누적된 투표 가능 인구수
                voting_population += voting_num
            break

    f.close()
    print(f'{city_name}전체 인구수: {city_population:,}명, \
          투표 가능 인구수: {voting_population:,}명')
    
    draw_piechart(city_name, city_population, voting_population)

city = input()
get_voting_population(city)

