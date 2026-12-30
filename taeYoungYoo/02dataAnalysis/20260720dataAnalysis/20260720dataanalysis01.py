# import csv

# f = open('daegu.csv', 'r', encoding='utf-8')

# datas = csv.reader(f, delimiter=',')
# print(f) # <_io.TextIOWrapper name='daegu.csv' mode='r' encoding='utf-8'>
# print(datas) # <_csv.reader object at 0x7eefed2a9380>

# # for data in datas:
# #     print(data)

# # pd에 head처럼 5개만 읽어와라
# count = 0
# for data in datas:
#     if count > 5:
#         break
#     else:
#         print(data)
#         count += 1


# f.close()



###################2 #######################
# import csv

# fin = open('daegu.csv', 'r', encoding='utf-8-sig') # \ufeff 삭제하기위해
# data = csv.reader(fin, delimiter=',')

# # newline='' 한 라인씩 건너뛰며 저장되는 현상 없앰
# fout = open('daegu-utf8.csv', 'w', encoding='utf-8-sig')
# wr = csv.writer(fout)

# for row in data:
#     for i in range(len(row)):
#         row[i] = row[i].replace('\t', '')
#     print(row)
#     wr.writerow(row)

# fin.close()
# fout.close()
# print('파일 저장 완료')


################# 3 ##################################
# import csv

# f = open('daegu-utf8.csv', 'r', encoding='utf-8-sig') # \ufeff 삭제하기위해
# data = csv.reader(f, delimiter=',')
# header = next(data)
# print(header)

# count = 1
# for row in data:
#     print(row)
#     if count >= 5:
#         break
#     count += 1


# f.close()


########################## 4 ########################################
# import csv

# def get_lowhigh_numpy(data):
#     '''
#     대구 최저기온 날짜와 그때 온도
#     대구 최고기온 날짜와 그때 온도
#     '''
#     min_temp = 1000
#     max_temp = -999
#     min_date = '0000-00-00'
#     max_date = '0000-00-00'
#     header = next(data)

#     for row in data:
#         if row[3] == '' or row[4] == '':
#             continue

#         day_min_temp = float(row[3])
#         day_max_temp = float(row[4])
#         if day_min_temp < min_temp:
#             min_temp = day_min_temp
#             min_date = row[0]
        
#         elif day_max_temp > max_temp:
#             max_temp = day_max_temp
#             max_date = row[0]

#     print(f'대구 최저기온은 {min_date}일에 {min_temp}도입니다.')
#     print(f'대구 최고기온은 {max_date}일에 {max_temp}도입니다.')



# def main():
#     f = open('daegu-utf8.csv', 'r', encoding='utf-8-sig')
#     data = csv.reader(f)
#     get_lowhigh_numpy(data)
#     f.close()

# main()

# # 리스트는 링크드 리스트이다.
################### 4 ###############################################
# import csv
# import matplotlib.pyplot as plt

# f = open('daegu-utf8.csv', encoding='utf-8-sig')
# data = csv.reader(f)

# header = next(data)
# result = []

# for row in data:
#     if row[4] != '': # 최고 기온 데이터 값이 있으면, 리스트에 추가(append)
#         result.append(float(row[4]))


# print(len(result))
# f.close()
# plt.figure(figsize=(10, 2))
# plt.plot(result, 'r')
# plt.savefig('saving_data_list.jpg')
# plt.show()


# ################## 5 ###############
# import csv 
# import matplotlib.pyplot as plt
# import koreanize_matplotlib

# f = open('daegu-utf8.csv', encoding='utf-8-sig')
# data = csv.reader(f)
# next(data)
# result = []

# for row in data:
#     if row[-1] != '': # 최고 기온을 리스트에 저장
#         result.append(float(row[-1]))

# f.close()
# plt.figure(figsize=(10, 2))
# plt.hist(result, bins=500, color='blue')

# plt.rcParams['axes.unicode_minus'] = False
# plt.title('1907년부터 2025년까지 대구 최고 기온 히스토그램')
# plt.show()


##################### 6 #######################
# date_string1 = '2024 01 01'
# # 공백 기준으로 분리
# print(date_string1.split())

# # 구분자: '-' 기준으로 분리
# date_string2 = '2023-12-31'
# split_date_string = date_string2.split('-')
# print(split_date_string)

# year = split_date_string[0]
# month = split_date_string[1]
# day = split_date_string[2]

# print(f'{year}년 {month}월 {day}일')


# import csv
# import matplotlib.pyplot as plt
# import koreanize_matplotlib

# f = open('daegu-utf8.csv', encoding='utf-8-sig')
# data = csv.reader(f)
# next(data)
# aug = []
# jan = []

# for row in data:
#     if row[0] != '' and row[4] != '':
#         month = row[0].split('-')[1]
#         if month == '08':
#             aug.append(float(row[-1]))
#         if month == '01':
#             jan.append(float(row[-1]))


# f.close()
# plt.hist(aug, bins= 100, color='tomato', label='Aug')
# plt.hist(jan, bins= 100, color='b', label='Jan')
# plt.xlabel('Temperature')
# plt.rcParams['axes.unicode_minus'] = False
# plt.title('대구 1월과 8월의 최고 기온')
# plt.legend()
# plt.show()

####################################7 #############################
# import csv
# import matplotlib.pyplot as plt
# import platform
# import koreanize_matplotlib

# def draw_lowhigh_graph(month, day):
#     f = open('daegu-utf8.csv', encoding='utf-8-sig')
#     data = csv.reader(f)
#     next(data)
#     result = []
#     for row in data:
#         if row[-1] != '':
#             date_string = row[0].split('-')
#             if date_string[1] == month and date_string[2] == day:
#                 result.append(float(row[-1])) # 최고 기온을 실수형으로 변환 후 리스트에 추가
    
#     f.close()
#     plt.figure(figsize=(15, 2))
#     plt.plot(result, 'royalblue')
#     plt.rcParams['axes.unicode_minus'] = False
#     plt.title(f'매년 {month}월 {day}일 최고 기온 변화')
#     plt.show()


# month, date = input('날짜(월 일)를 입력하세요').split()
# draw_lowhigh_graph(month, date)


# import csv
# import matplotlib.pyplot as plt
# import platform
# import koreanize_matplotlib

# def draw_lowhigh_graph(start_year, month, day):
#     f = open('daegu-utf8.csv', encoding='utf-8-sig')
#     data = csv.reader(f)
#     next(data)
#     high_temp = []
#     low_temp = []
#     x_year = []
#     for row in data:
#         if row[-1] != '' and row[-2] != '':
#             date_string = row[0].split('-')
#             if int(date_string[0]) >= start_year and int(date_string[1]) == month and int(date_string[2]) == day:
#                 high_temp.append(float(row[-1]))
#                 low_temp.append(float(row[-2]))
#                 x_year.append(date_string[0])

#     f.close()
#     plt.figure(figsize=(20, 4))
#     plt.plot(x_year, high_temp, 'hotpink', marker='o', label='최고 기온')
#     plt.plot(x_year, low_temp, 'royalblue', marker='s', label='최저 기온')

#     if platform.system() =='Windows':
#         plt.rcParams['font.family'] = 'Malgun Gothic'
#     else:
#         plt.rcParams['font.family'] = 'AppleGothic'

#     plt.rcParams['axes.unicode_minus'] = False
#     plt.title(f'{start_year} 이후로 {month}월 {day}일의 온도변화 그래프', size = 16)
#     plt.legend(loc = 2)
#     plt.xlabel('year')
#     plt.ylabel('temperature')
#     plt.show()

# year, month, day = input('연 월 일을 입력하세요').split()
# draw_lowhigh_graph(int(year), int(month), int(day))


################### let's go pandas ################################
import pandas as pd
weather_df = pd.read_csv('daegu-utf8.csv', encoding='utf-8-sig')
print(weather_df.info())
print(weather_df['날짜'].dtype)

# 날짜 타입의 경우 datetime 형식으로 바꾸어주어야함
weather_df['날짜'] = pd.to_datetime(weather_df['날짜'], format='%Y-%m-%d')
print(weather_df['날짜'].dtype)

# 결측치 개수 구하기
print(weather_df.head())
print(weather_df.shape)
num_rows = weather_df.shape[0]
print(num_rows - weather_df.count()) # 결측치 개수 구하기

# 결측치 처리
weather_df = weather_df.dropna(axis=0)
print(weather_df.count())
print(weather_df.head())

# 엑셀로 저장하기
# weather_df.to_csv('daegu-utf8-df.csv', index=False, mode = 'w', encoding='utf-8-sig')

print('특정 연도와 달의 최고, 최저 기온 평균값 계산')

year_df = weather_df[weather_df['날짜'].dt.year == 2024]
month_df = year_df[year_df['날짜'].dt.month==8]
print(month_df.head())
print(len(month_df))

max_temp_mean = round(month_df['최고기온(℃)'].mean(), 1)
min_temp_mean = round(month_df['최저기온(℃)'].mean(), 1)
print(f'2024년 8월 최저기온 평균: {min_temp_mean}, 최고기온 평균{max_temp_mean}')


# 1990년대와 2010년대 최고 기온 비교
import matplotlib.pyplot as plt
def draw_two_plots(title, x_data, max_temp_list1, label_y1, max_temp_list2, label_y2):
    plt.rcParams['axes.unicode_minus'] = False
    plt.figure(figsize=(10, 4))
    plt.plot(x_data, max_temp_list1, marker='s', markersize=6, color='b', label=label_y1)
    plt.plot(x_data, max_temp_list2, marker='s', markersize=6, color='r', label=label_y2)
    plt.xticks(x_data)

    plt.title(title)
    plt.legend()
    plt.show()


def main():
    search_month = int(input('1990년대와 2010년대를 비교할 월을 입력하세요:'))
    col_name = '최고기온(℃)'
    first_decade = 1990
    second_decade = 2010

    weather_df = pd.read_csv('daegu-utf8-df.csv', encoding='utf-8-sig')
    weather_df['날짜'] = pd.to_datetime(weather_df['날짜'], format='%Y-%m-%d')

    print(weather_df.dtypes)

    # 입력 받은 월의 데이터만 미리 필터링
    month_df = weather_df[weather_df['날짜'].dt.month == search_month]

    first_decade_temps = [0] * 10
    second_decade_temps = [0] * 10

    for year in range(10):
        y1 = first_decade + year
        target_year1 = month_df[month_df['날짜'].dt.year == y1]
        year_mean1 = target_year1[col_name].mean()
        first_decade_temps[year] = float(round(year_mean1,1))

        y2 = second_decade + year
        target_year2 = month_df[month_df['날짜'].dt.year == y2]
        year_mean2 = target_year2[col_name].mean()
        second_decade_temps[year] = float(round(year_mean2, 1))

    
    print(f'{first_decade}년대 {search_month}월 {col_name} 기온: {first_decade_temps}')
    print(f'{second_decade}년대 {search_month}월 {col_name} 기온: {second_decade_temps}')

    first_decade_temp_mean = round(sum(first_decade_temps) / len(first_decade_temps), 1)
    second_decade_temp_mean = round(sum(second_decade_temps) / len(second_decade_temps), 1)

    print(f'{first_decade}년대 {search_month}월 전체 {col_name} 평균: {first_decade_temp_mean}')
    print(f'{second_decade}년대 {search_month}월 전체 {col_name} 평균: {second_decade_temp_mean}')

    x_data = list(range(10))
    draw_two_plots(f'{search_month}월 {col_name} 비교', x_data,
                   first_decade_temps, str(first_decade)+'년대',
                   second_decade_temps, str(second_decade)+'년대')
    

main()