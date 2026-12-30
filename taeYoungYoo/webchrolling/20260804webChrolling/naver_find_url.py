# from urllib.request import urlopen
# from bs4 import BeautifulSoup

# html = urlopen('https://www.naver.com/')
# soup = BeautifulSoup(html, 'html.parser')
# print(soup.find('h1'))
# print(soup.find_all('h1'))

# # html 파싱해서 그냥 일반 사이트에서 데이터 크롤링하기 
# from urllib.request import urlopen
# from bs4 import BeautifulSoup

# html = urlopen('https://www.pythonscraping.com/pages/page1.html')
# soup = BeautifulSoup(html, 'html.parser')
# print(soup.h1)
# print(soup.h1.string)
# print(soup.h1.text)

# from urllib.request import urlopen
# from urllib.error import HTTPError
# from urllib.error import URLError

# try:
#     html = urlopen('http://www.pythonscraping.com/pages/error.html')
# except HTTPError as e:
#         print(e)
# except URLError as e:
#     print('The server could not be found!')
# else:
#     print('It worked!')



# import html
# from urllib.request import urlopen
# from urllib.error import HTTPError
# from bs4 import BeautifulSoup
# def get_title(url, tag):
#     try:
#         html = urlopen(url)
#         bs = BeautifulSoup(html, 'html.parser')
#         value = bs.find(tag)
#         print(bs.h2.text)
#     except HTTPError as e:
#         return None
#     except AttributeError as e:
#         print(f'AttributeError: {e}')
#         return None
#     else:
#         return value

# url = 'http://www.pythonscraping.com/pages/page1.html'
# tag = 'h2'
# value = get_title(url, tag)

# if value == None:
#     print(f'{tag} could not be found')
# else:
#     print(value)


# import requests
# from bs4 import BeautifulSoup

# response = requests.get('http://www.pythonscraping.com/pages/page1.html')
# soup = BeautifulSoup(response.text, 'html.parser')
# print(soup.h1.text)

from urllib.request import urlopen
from urllib.request import Request
from bs4 import BeautifulSoup

melon_url = 'https://www.melon.com/chart/index.htm'
urlrequest = Request(melon_url, headers={'User-Agent': 'Mozilla/5.0'})

html = urlopen(urlrequest)
soup = BeautifulSoup(html, 'html.parser')

print(soup)
