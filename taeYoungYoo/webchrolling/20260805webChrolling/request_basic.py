import requests
from bs4 import BeautifulSoup
# 데이터 크롤링 정석
# 1. 긁는다.
url = 'https://www.w3schools.com/python/python_numbers.asp'
response = requests.get(url)

# print(response.text)
# 2. 부순다.
soup = BeautifulSoup(response.text, 'html.parser')

# 3. 찾는다.
# find_all 함수 쓰면 리스트 형태로 값이 들어옴.
div_tags = soup.find_all('div', {'class': 'w3-code'})
# print(div_tags)

# br태그있으면 줄바꿈 박아서 정렬하기
for div_tag in div_tags:
    # 현재 div 안의 모든 br 태그를 줄바꿈 문자로 교체
    br_tags = div_tag.find_all('br')
    print(br_tags)
    for br_tag in br_tags:
        br_tag.replace_with('\n')
        print(br_tag)

    # 나머지 html 태그를 제거하고 글자만 추출
    print(div_tag.text)

########################## 여기까지가 정석 근데 어때? 어렵지? 귀찮지? 그래서 너를 위해 다음코드를 준비했다. #####################

