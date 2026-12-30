from urllib.request import urlopen
from bs4 import BeautifulSoup
import pandas as pd
import numpy as np

shop_name = []
region = []
addr = []
call = []

for i in range(1, 46):
    url = f'https://www.hollys.co.kr/store/korea/korStore2.do?pageNo={i}&sido=&gugun=&store='
    page = urlopen(url)
    soup = BeautifulSoup(page, 'html.parser')
    data = soup.select('tbody td')

    for j in range(int(len(data) / 6)):
        shop_name.append(data[0 + j * 6].text)
        region.append(data[1 + j * 6].text)
        addr.append(data[3 + j * 6].text)
        call.append(data[5 + j * 6].text)

idx = np.arange(len(shop_name)) + 1
for i in range(len(idx)):
    print(f'[{idx[i]:3d}]: 매장이름: {shop_name[i]}, 지역: {region[i]}, 주소: {addr[i]}, 전화번호: {call[i]}')

print(f'전체 매장 수: {len(idx)}')

df = pd.DataFrame({'순번' : idx, '매장이름' : shop_name, '지역' : region, '주소' : addr, '전화번호' : call})
df.to_csv('hollys_branches.csv', encoding = 'utf-8', index = False)
print('hollys_branches.csv 파일 저장 완료')