import csv
import matplotlib.pyplot as plt

plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.family'] = 'Malgun Gothic'

with open('subwaytime.csv', encoding='utf-8-sig') as f:
    data = csv.reader(f)
    header1 = next(data)
    header2 = next(data)
    cols = ['1호선', '2호선', '3호선', '4호선', '5호선', '6호선', '7호선']
    max_num_list = [0] * len(cols)
    max_num_station = [None] *len(cols)

    # 데이터를 행단위로 순회
    for row in data:
        hosun_num = row[1]
        station_name = row[3]
        seven_down = int(row[11])
        eight_down = int(row[13])
        go_to_work = seven_down + eight_down
        for col_idx in range(len(cols)):
            # 만약 호선의 수가 콜럼에 있는 호선중 있으면
            if hosun_num == cols[col_idx]:
                # max_num_list안에 있는 값과 gotowork수 비교
                if max_num_list[col_idx] < go_to_work:
                    # 출근시간에 몇명이 탔는지랑 어느역에 탔는지 2개를 업데이트
                    max_num_list[col_idx] = go_to_work
                    max_num_station[col_idx] = station_name

    
    for num_idx in range(len(cols)):
        print(f'출근 시간대 {cols[num_idx]} 최대 하차역: {max_num_station[num_idx]}역, 하차인원: {max_num_list[num_idx]}명')


# bar chart 그리기
plt.figure(figsize=(12, 6))

bars = plt.bar(cols, max_num_list)

plt.title('출근 시간대 호선별 최대 하차 인원')
plt.xlabel('최대 하차역')
plt.ylabel('하차 인원(명)')
plt.grid(axis='y', alpha=0.3)

# x축 눈금을 역 이름 + 호선으로 변경
x_labels = [
    f'{max_num_station[i]}역\n{cols[i]}'
    for i in range(len(cols))
]

plt.xticks(
    range(len(cols)),
    x_labels
)

# 막대 위에 하차 인원 표시
for i in range(len(cols)):
    plt.text(
        i,
        max_num_list[i] + 5000,
        f'{max_num_list[i]:,}명',
        ha='center',
        va='bottom',
        fontsize=9
    )

plt.tight_layout()
plt.show()
