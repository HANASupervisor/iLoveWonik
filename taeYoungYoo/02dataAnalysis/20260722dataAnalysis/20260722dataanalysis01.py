# import csv

# f = open('subwayfee.csv', encoding='utf-8-sig')
# data = csv.reader(f)
# header = next(data)

# print(header)
# print()

# i=1
# for row in data:
#     if i > 5:
#         break
#     else:
#         print(row)
#         i += 1

# f.close()


# # 유임 승차 대 무임승차 비율(rate) 계산
# import csv

# f = open('subwayfee.csv', encoding='utf-8-sig')
# data = csv.reader(f)
# header = next(data)

# fee = 4 # 돈낸 사람 인덱스
# free = 6 # 무임승차자 인덱스

# for row in data:
#     row[fee] = int(row[fee])
#     row[free] = int(row[free])
#     rate = row[fee] / (row[fee] + row[free])

#     if row[free] == 0: # 이코드를 쓴 목적은 무임승차자가 어느역에서 한명도 없었는지를 추출하기위해 사용
#         print(row)

# f.close()

# # 최대 무임승차 비율 확인
# import csv

# f = open('subwayfee.csv', encoding='utf-8-sig')
# data = csv.reader(f)
# header = next(data)

# max_rate = 0
# max_row = []
# fee = 4 # 돈낸 사람 인덱스
# free = 6 # 무임승차자 인덱스

# for row in data:
#     row[fee] = int(row[fee])
#     row[free] = int(row[free])

#     if row[free] != 0:
#         rate = (row[free]*100)/ (row[fee] + row[free])
#         if rate > max_rate:
#             max_rate = round(rate, 2)
#             max_row = row
#             print(f'{max_row}: {max_rate}%')


# print('무임 승차 비율이 최대인 역정보')
# print(f'{max_row}: {max_rate}')
# f.close()


# # 유동인구가 10만명 이상인 최대 유임 승차 인원이 있는 역은?
# import csv

# f = open('subwayfee.csv', encoding='utf-8-sig')
# data = csv.reader(f)
# header = next(data)

# max_rate = 0
# max_row = []
# fee = 4 # 돈낸 사람 인덱스
# free = 6 # 무임승차자 인덱스

# for row in data:
#     row[fee] = int(row[fee])
#     row[free] = int(row[free])
#     total_count = row[fee] + row[free]

#     if (row[free] != 0) and (total_count >= 100000):
#         rate = row[fee] / total_count
#         if rate > max_rate:
#             max_rate = round(rate, 2)
#             max_row = row
#             max_total_num = total_count
#             print(f'{max_row[1]} {max_row[3]} 전체 인원: {max_total_num:,} 명, '
#                   f'유임승차 인원: {max_row[4]:,}명,'
#                   f'유임승차 비율: {round(max_rate * 100, 1):,} %')


# print('-' * 80)
# print('최대 유임 승차역')
# print(f'{max_row[1]} {max_row[3]} 전체인원: {max_total_num}명, '
#       f'유임승차인원: {max_row[fee]:,}명, '
#       f'유임승차 비율: {round(max_rate* 100,1):,}%')


# f.close()


###
# import csv

# max_num = [0] * 4
# max_station = [None] * 4
# label = ['유임승차', '유임하차', '무임승차', '무임하차']

# # 파일 자동으로 닫기위해 with 구문사용
# with open('subwayfee.csv', encoding='utf-8-sig') as f:
#     data = csv.reader(f)
#     header = next(data)

#     for row in data:
#         for i in range(4, 8):
#             row[i] = int(row[i])
#             if row[i] > max_num[i-4]:
#                 max_num[i-4] = row[i]
#                 max_station[i-4] = row[3] + ' ' + row[1] # '역이름 지하철 노선' 추가

# for i in range(4):
#     print(f'{label[i]}: {max_station[i]} {max_num[i]:,}명')

# 파이차트 시각화
# import csv
# import matplotlib.pyplot as plt
# import koreanize_matplotlib

# label = ['유임승차', '유임하차', '무임승차', '무임하차']
# color_list = ['#ff9999', '#ffc000', '#8fd9b6', '#d395d0'] # 파이 차트 컬러 값
# pic_count = 0

# with open('subwayfee.csv', encoding='utf-8-sig') as f:
#     data = csv.reader(f)
#     header = next(data)

#     for row in data:
#         for i in range(4, 8):
#             row[i] = int(row[i])

#         print(row)
#         plt.figure(dpi=100)
#         plt.title(row[3] + ' ' + row[1])
#         plt.pie(row[4:8], labels=label, colors=color_list, autopct='%.1f%%', shadow=True)
#         plt.savefig('img/' + row[3] + ' ' + row[1] + '.png')
#         plt.close()

#         pic_count += 1
#         if pic_count >= 10:
#             break


# # 시간대별 지하철 이용 인원수
# import csv

# result = []
# total_number = 0

# with open('subwaytime.csv', encoding='utf-8-sig') as f:
#     data = csv.reader(f)
#     header1 = next(data)
#     header2 = next(data)

#     for row in data:
#         row[4:] = map(int, row[4:])
#         total_number += row[4] # 새벽 4시에 전체 승차인원
#         result.append(row[4])

# print(f"총 지하철 역의 수: {len(result)}")
# print(f'새벽 4시 승차인원: {total_number:,}')


# # 시간대별 지하철 이용 인원수
# import csv
# import matplotlib.pyplot as plt
# import koreanize_matplotlib


# result = []
# total_number = 0

# with open('subwaytime.csv', encoding='utf-8-sig') as f:
#     data = csv.reader(f)
#     header1 = next(data)
#     header2 = next(data)
#     result = []
#     total_number = 0
#     max_num = -1
#     max_station = ''

#     for row in data:
#         row[4:] = map(int, row[4:])
#         total_number += row[4] # 새벽 4시에 전체 승차인원
#         result.append(row[4])
#         if row[4] > max_num:
#             max_num = row[4]
#             max_station= row[3]


# print(f"총 지하철 역의 수: {len(result)}")
# print(f'새벽 4시 승차인원: {total_number:,}, 인원수: {max_num:,}')
# result.sort()
# plt.figure(dpi=100)
# plt.bar(range(len(result)), result)
# plt.title('새벽 4시 지하철 승차인원 현황')
# plt.savefig('img/' + '새벽 4시 지하철 승차인원 현황'+ '.png')
# plt.show()


# ### 출근 시간대 지하철 이용 현황
# import csv
# import matplotlib.pyplot as plt
# import koreanize_matplotlib

# with open('subwaytime.csv', encoding='utf-8-sig') as f:
#     data = csv.reader(f)
#     next(data)
#     next(data)
#     result = []

#     max_num = -1
#     max_station = ''

#     for row in data:
#         row[4:] = map(int, row[4:])
#         row_sum = sum(row[10: 15: 2])
#         # row_sum = row[10] + row[12] + row[14]
#         result.append(row_sum)
#         if row_sum > max_num:
#             max_num = row_sum
#             max_station = row[3] + '(' + row[1] + ')'

# print(f'최대 승차 인원역: {max_station} {max_num:,}')
# result.sort(reverse=True)

# # 1행 2열의 그래프 그리기
# plt.figure(figsize=(10, 4))
# ax1 = plt.subplot(1, 2, 1)
# plt.title('10개역의 승차 인원수', size = 12)
# plt.bar(range(10), result[0:10])
# plt.ylabel('승차 인원수')

# ax2 = plt.subplot(1, 2, 2, sharey=ax1) # y변수를 공유한다.
# plt.title('전체 역의 승차인원수', size= 12)
# plt.bar(range(len(result)), result)

# plt.suptitle('출근시간대 승차 인원현황', size = 20)
# plt.tight_layout()
# plt.savefig('img/출근 시간대 지하철이용현황.png')
# plt.show()


# # 출근 시간대 승차인원이 많은 10개의 역 이름 찾기
# import csv
# import matplotlib.pyplot as plt
# import koreanize_matplotlib

# with open('subwaytime.csv', encoding='utf-8-sig') as f:
#     data = csv.reader(f)
#     next(data)
#     next(data)

#     station_list = []

#     for row in data:
#         row[4:] = map(int, row[4:])
#         passenger_num = sum(row[10:15:2])

#         station_name = row[3] + '(' + row[1] + ')'
#         # 튜플 (역이름, 승차인원) 형태로 리스트에 저장
#         station_list.append((station_name, passenger_num))


# sorted_passenger_list = sorted(station_list,
#                                key=lambda x: x[1],
#                                reverse=True)

# index = 1
# for station in sorted_passenger_list[:10]:
#     print(f'[{index}]: {station[0]} {station[1]:,}')
#     index += 1

# station_name, station_passenger = zip(*sorted_passenger_list[:10])

# plt.figure(figsize=(8, 6))
# plt.title('출근 시간대 승차인원이 가장 많은 10개 역', size = 16)
# plt.bar(range(len(station_passenger)), station_passenger)

# plt.xticks(range(len(station_name)), station_name,
#            rotation= 70, fontsize=8)
# plt.ylabel('승차인원수')
# plt.tight_layout()
# plt.show()




# ## 시간대별 가장 많이 승차하는 역 정보 분석
# import csv
# import matplotlib.pyplot as plt
# import koreanize_matplotlib

# with open('subwaytime.csv', encoding='utf-8-sig') as f:
#     data = csv.reader(f)
#     header1 = next(data)
#     header2 = next(data)
#     max_city_people_time = [0] * 23
#     max_station = [''] * 23
#     xtick_list = []

#     for time in range(4, 27):
#         n = time % 24
#         xtick_list.append(str(n))

#     for row in data:
#         row[4:] = map(int, row[4:])
#         for hour in range(23):
#             a = row[hour * 2 + 4]
#             if a > max_city_people_time[hour]:
#                 max_city_people_time[hour] = a
#                 max_station = xtick_list[hour] + '시:' +row[3]

#     print(max_city_people_time)
#     print(max_station)


# 지하철 시간대별 이용현황: 엑셀파일 및 Pandas 활용
import pandas as pd
# from tabulate import tabulate

# 지하철 시간대별 이용현황
df = pd.read_excel('subway.xls', sheet_name='지하철 시간대별 이용현황', header=[0, 1])
print(df.head())

print(df.columns)

print(df[('호선명', 'Unnamed: 1_level_1')])
print(df[('지하철역', 'Unnamed: 3_level_1')])

commute_time_df = df.iloc[:, [1,3,10,12,14]]
print(commute_time_df)


print(commute_time_df.dtypes)

# 천단위 콤마 제거
cols = [('07:00:00~07:59:59', '승차'), ('08:00:00~08:59:59', '승차'), ('09:00:00~09:59:59', '승차')]
commute_time_df.loc[:, cols] = commute_time_df.loc[:, cols].map(lambda list_ex: list_ex.replace(',', ''))
print(commute_time_df.loc[:, cols])


commute_time_df = commute_time_df.astype({col: 'int64' for col in cols})
print(commute_time_df.info())

row_sum_series = commute_time_df.sum(axis=1, numeric_only=True)
passenger_number_list = row_sum_series.to_list()
print(row_sum_series)


max_number = row_sum_series.max()
print(max_number)

max_index = row_sum_series.idxmax()
max_line, max_station = commute_time_df.iloc[max_index, [0, 1]]

print(f'출근 시간대 최대 승차 인원역: {max_line} {max_station} {max_number:,} 명')