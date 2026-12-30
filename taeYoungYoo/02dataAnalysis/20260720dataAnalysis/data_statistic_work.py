import csv
import pandas as pd
import matplotlib.pyplot as plt


# 폴더 열고 불러오기
data = pd.read_csv('daegu-utf8.csv')

# 해당 기간동안 최고기온 평균값 및 최저기온 평균값 계산
start_year = int(input('시작 연도를 입력하세요: '))
end_year = int(input('마지막 연도를 입력하세요: '))
month = int(input('기온 변화를 측정할 달을 입력하세요: '))
data.columns = ['날짜', '지점', '평균기온', '최저기온', '최고기온']
# 날짜 타입 변환
data['날짜'] = pd.to_datetime(data['날짜'])

# 선택된 달에 해당하는 모든 데이터 긁음
month_df = data[data['날짜'].dt.month == month]

# 여기서 연도별로 인덱싱 진행함
year_month_df = month_df[(month_df['날짜'].dt.year >= start_year) & (month_df['날짜'].dt.year <= end_year)]

average_month_list = []
conclusion_min_list = []
conclusion_max_list =[]

for year in range(start_year, end_year + 1):
    year_month_average_df = year_month_df[year_month_df['날짜'].dt.year == year]
    # print(year_month_average_df)

    min_temp = round(year_month_average_df['최저기온'].mean(), 1)
    max_temp = round(year_month_average_df['최고기온'].mean(), 1)

    conclusion_min_list.append(min_temp)
    conclusion_max_list.append(max_temp)



print(f'{start_year}년부터 {end_year}년까지 {month}월의 기온 변화')
print(f'{month}월 최저기온 평균')
print(*conclusion_min_list)
print(f'{month}월 최고기온 평균')
print(*conclusion_max_list)

x_year = set(year_month_df['날짜'].dt.year)
x_year = list(x_year)
# print(x_year)

plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False
plt.figure(figsize=(10,2))
plt.plot(x_year, conclusion_min_list, color='royalblue', marker='s', label='최저기온')
plt.plot(x_year, conclusion_max_list, color='red', marker='s', label='최고기온')

plt.title(f'{start_year}년부터 {end_year}년까지 {month}월의 기온 변화')
plt.legend(loc = 'lower left')
plt.show()


