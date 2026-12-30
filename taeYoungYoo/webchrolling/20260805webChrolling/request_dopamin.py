# # 서영아 크롤링이란 간단하다
# # 1. 긁는다
# # 2. 부순다
# # 3. 찾는다
# # 이 3가지만 이해한다면 크롤링은 끝난다. 잔소리 그만하고 시작하겠다
# # 1. 긁는다
import requests
from bs4 import BeautifulSoup
# # 연애혁명 웹툰 번호
# webToonCodeNumber = 570503
# url = f'https://comic.naver.com/api/article/list?titleId={webToonCodeNumber}'
# response = requests.get(url)
# # 2. 부순다
# data = response.json()

# # 3. 찾는다.
# for title in data['articleList']:
#     print(title['subtitle'])

# 버전 2: 주석을 해제하고 실행하세요
# 사실 여기서 끝! But 하지만 자고로 크롤러란 움직이면서 정보를 긁어야 진정한 크롤러라고 할수 있지
# 업그레이드 버전 돌려줘? 
# 외모지상주의 번호: 641253
# 호랑이형님 번호: 650305
# 그럼 시작한다.
webToonCodeNumber_list =[570503, 641253, 650305]
webtoon_title_list =[]
for CodeNumber in webToonCodeNumber_list:
    temp_list =[]
    # 1. 긁는다.
    url = f'https://comic.naver.com/api/article/list?titleId={CodeNumber}'
    response = requests.get(url)
    # 2. 부순다
    data = response.json()
    # 3. 찾는다
    for title in data['articleList']:
        temp_list.append(title['subtitle'])
    webtoon_title_list.append(temp_list)

print(webtoon_title_list)



#account > div.MyView-module__my_info___GNmHz > div > div > div.MyView-module__desc_new___BJQbF > a:nth-child(4)