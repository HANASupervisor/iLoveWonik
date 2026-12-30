import requests
from bs4 import BeautifulSoup
import pandas as pd

# # 1. 긁는다.
# pageNum = 1
# url= f'https://www.hollys.co.kr/store/korea/korStore2.do?pageNo={pageNum}&sido=&gugun=&store='
# response = requests.get(url)

# # 2. 부순다. 
# soup = BeautifulSoup(response.text, 'html.parser')

# selectors = (
#     '#contents > div.content > fieldset > fieldset > div.tableType01 > table > tbody > tr > td.noline.center_t',
#     '#contents > div.content > fieldset > fieldset > div.tableType01 > table > tbody > tr > td:nth-child(2) > a',
#     '#contents > div.content > fieldset > fieldset > div.tableType01 > table > tbody > tr > td:nth-child(4) > a',
#     '#contents > div.content > fieldset > fieldset > div.tableType01 > table > tbody > tr > td:nth-child(6)'
# )

conclusion_list = [
    [],
    [],
    [],
    []
]

for pagenumber in range(1, 46):
    print(f'{pagenumber} 크롤링 중')
    url= f'https://www.hollys.co.kr/store/korea/korStore2.do?pageNo={pagenumber}&sido=&gugun=&store='
    response = requests.get(url)
    # 2. 부순다. 
    soup = BeautifulSoup(response.text, 'html.parser')

    selectors = (
        '#contents > div.content > fieldset > fieldset > div.tableType01 > table > tbody > tr > td.noline.center_t',
        '#contents > div.content > fieldset > fieldset > div.tableType01 > table > tbody > tr > td:nth-child(2) > a',
        '#contents > div.content > fieldset > fieldset > div.tableType01 > table > tbody > tr > td:nth-child(4) > a',
        '#contents > div.content > fieldset > fieldset > div.tableType01 > table > tbody > tr > td:nth-child(6)'
    )

    for selector_idx in range(len(selectors)):
        data = soup.select(selectors[selector_idx])
        for idx in range(len(data)):
            rows = data[idx].text
            conclusion_list[selector_idx].append(rows)

# 이렇게 conclusion_list 뽑았으면 저장한다.pd
df = pd.DataFrame(conclusion_list).T
df.columns=['지역', '매장명', '주소', '전화번호']
df.index.name='순번'

print(df.to_excel('con_list.xlsx'))

for col in range(len(df)):    
    print(f"{df.iloc[:,0]}매장이름: {df.iloc[:,2]}, 지역: {df.iloc[:,1]}, 주소: {df.iloc[:,3]}, 전화번호: {df.iloc[:,4]}")
