import pandas as pd
import re

df = pd.read_excel('con_list.xlsx')
print(df.head())

flag = True
while flag:
    user_input = input('검색할 매장의 지역을 입력하세요.')
    # 만약 user_input이 quit이면 종료
    if user_input =='quit':
        flag = False
    # set으로 중복 제거하고 안에 있는지 확인하고 있으면 뽑는다.
    region_set = set(df.loc[:,'지역'].dropna())
    matched_region = []

    # 정규표현식으로 입력한 글자가 포함된 지역 검색
    for region in region_set:
        if re.search(user_input, region):
            matched_region.append(region)

    # 검색된 지역이 없는 경우
    if len(matched_region)== 0:
        print('검색된 매장이 없습니다.')

    # 검색된 지역이 있는 경우
    else:
        result_df = df[df.loc[:,'지역'].isin(matched_region)]
        market_len = len(result_df)
        print(f'검색된 매장 수: {market_len}')
        print(result_df.loc[:,['매장명', '주소', '전화번호']])
    
