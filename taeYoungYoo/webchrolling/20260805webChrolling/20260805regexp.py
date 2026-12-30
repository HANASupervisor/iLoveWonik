# from bs4 import BeautifulSoup

# html_text = "<span class='red'>Heavens! what a virulent attack!</span>"

# soup = BeautifulSoup(html_text, 'html.parser')

# span_tag = soup.find('span')
# print(span_tag)
# print(span_tag.attrs)
# print(span_tag.attrs['class'])
# print(span_tag.text)


# from urllib.request import urlopen
# from bs4 import BeautifulSoup

# html = urlopen('http://www.pythonscraping.com/pages/warandpeace.html')
# soup = BeautifulSoup(html, 'html.parser')

# # 등장인물의 이름 녹색 조회해보자
# name_list = soup.find_all('span', {'class': 'green'})
# for name in name_list:
#     print(name.text)

# #### find_all(string='검색어')
# # 대소문자 구분
# # 검색어: 'the prince'
# from urllib.request import urlopen
# from bs4 import BeautifulSoup

# html = urlopen('http://www.pythonscraping.com/pages/warandpeace.html')
# soup = BeautifulSoup(html, 'html.parser')

# # 등장인물의 이름: 녹색
# name_list = soup.find_all('span', {'class': 'green'})
# for name in name_list:
#     print(name.text)

import re
m = re.match('[a-z]+', 'Python')
print(m)
print(re.search('apple', 'I like apple!'))

# compile() 사용: 객체 생성
p = re.compile('[a-z]+') # 알파벳 소문자
m = p.match('python')
print(m)
print(p.search('I like apple 123'))


m = re.match('[a-z]+', 'pythoN') # 'pythoN'의 처음부터 소문자 검사
print(m)

m = re.match('[a-z]+', 'pYthon') # 첫 문자는 소문자
print(m)

print(re.match('[a-z]+', 'regex python'))
print(re.match('[a-z]+', 'regexpython'))

print(re.match('[a-z]+', 'regex pythoN'))
print(re.match('[a-z]+', 'regex pythoN'))

print(re.match('[a-z]+', 'regexPython'))
print(re.match('[a-z]+', 'regexpython'))

# findall() 함수
# 일치하는 모든 문자열을 리스트로 리턴
p = re.compile('[a-z]+') # 알파벳 소문자
print(p.findall('life is too short! Regular expression test'))

find_all = re.findall('[a-z]+', 'life is too short!. Regular expression test')
print(find_all)

# search 함수 
# 일치하는 첫번째 문자열만 리턴
result = p.search('I like apple 123')
print(result)

result = p.findall('I like apple 123')
print(result)


import re
# ^ .. $을 명시해야 정확한 자리수 검사가 이루어짐
tel_checker = re.compile(r'^(\d{2,3})-(\d{3,4})-(\d{4})$')

print(tel_checker.match('02-123-4567'))
print(tel_checker.match('02-123-4567').group())
print(tel_checker.match('02-123-4567').groups())


# groups(): 매칭 결과를 튜플로 출력
# group(): 매칭된 전체 문자열 반환
# group(index): 해당 인덱스에 매칭된 문자열 반환
# index=0: 전체 리턴
tel_checker = re.compile(r'^(\d{2,3})-(\d{3,4})-(\d{4})$')
m = tel_checker.match('02-123-4567')

print(m.groups())
print('group(): ', m.group()) # group(0)과 동일 결과
print('groups(0): ', m.group(0))
print('groups(1): ', m.group(1))
print('groups(2, 3): ', m.group(2, 3))
print('start(): ', m.start())
print('end(): ', m.end())

cell_phone = re.compile(r'^(01(?:0|1|[6-9]))-(\d{3,4})-(\d{4})$')
print(cell_phone.match('010-123-4567'))
print(cell_phone.match('019-1234-5678'))
print(cell_phone.match('001-123-4567'))
print(cell_phone.match('010-1234567'))

import re
# 전방 긍정 탐색(?=)
lookahead1 = re.search(f'.+(?=won)', '1000 won')
if (lookahead1 != None):
    print(lookahead1.group())
else:
    print('None')

lookahead2 = re.search(f'.+(?=am)','2023-01-26 am 10:00:01')
print(lookahead2.group())

# 전방 부정 탐색 (?!)
lookahead3 = re.search(r'\d{4}(?!-)', '010-1234-5678')
print(lookahead3.group())

from urllib.request import urlopen
from bs4 import BeautifulSoup
import re



############## 이걸로 이미지 크롤링 쌉가능(레츠고우 뉴 토키)
html = urlopen('http://www.pythonscraping.com/pages/page3.html')
soup = BeautifulSoup(html, 'html.parser')

# 정규식: ('img.*.jpg'): img 다음에 임의의 한 문자가 0회 이상
# - img.jpg, img1.jpg, imga.jpg 등
img_tag = re.compile('/img/gifts/img.*.jpg')
images = soup.find_all('img', {'src': img_tag})

for image in images:
    print(image, end=" -> ['src'] 속성값: ")
    print(image['src'])