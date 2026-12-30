# import os
# import requests

# # 1. 웹툰 목록 요청
# webtoon_code_number = 570503
# url = (
#     "https://comic.naver.com/api/article/list"
#     f"?titleId={webtoon_code_number}"
# )

# headers = {
#     "User-Agent": (
#         "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#         "AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
#     ),
#     "Referer": "https://comic.naver.com/"
# }

# response = requests.get(
#     url,
#     headers=headers,
#     timeout=10
# )
# response.raise_for_status()

# data = response.json()

# # 2. 이미지를 저장할 폴더 생성
# save_folder = "webtoon_images"
# os.makedirs(save_folder, exist_ok=True)

# # 3. 이미지 다운로드
# for article in data["articleList"]:
#     image_url = article["thumbnailUrl"]
#     episode_no = article["no"]

#     image_response = requests.get(
#         image_url,
#         headers=headers,
#         timeout=10
#     )
#     image_response.raise_for_status()

#     file_name = f"thumbnail_{episode_no}.jpg"
#     save_path = os.path.join(
#         save_folder,
#         file_name
#     )

#     with open(save_path, "wb") as file:
#         file.write(image_response.content)

#     print(f"{save_path} 저장 완료")

import re

# Wikipedia url의 4가지 주소 형태
urls = [
    "https://en.wikipedia.org/wiki/Kevin_Bacon", # 1. 완벽한 주소
    "http://en.wikipedia.org/wiki/Kevin_Bacon", # 2. 보안 없는 주소
    "//en.wikipedia.org/wiki/Kevin_Bacon", # 3. http: 또는 https: 가 생략된 주소
    "en.wikipedia.org/wiki/Kevin_Bacon" # 4. 전부 생략된 주소
]

def clean_url_regex_final(article):
    # 수정된 정규표현식 패턴 적용
    pattern = r"^(https?:)?(//)?en\.wikipedia\.org"

    # 패턴에 일치하는 앞부분을 찾아 빈칸('')으로 교체
    new_article = re.sub(pattern, '', article)
    return new_article

for url in urls:
    result = clean_url_regex_final(url)
    print(f'원본: {url}')
    print(f'결과: {result}')

from urllib.request import urlopen, Request
from urllib.parse import quote
from bs4 import BeautifulSoup
import random
import re
random.seed(None) # Python 3.9 이상 (None: 현재 시스템 시간을 사용하여 초기화)
def get_safe_url(article_url):
    safe_url= ''
    if article_url.isascii():
        safe_url = article_url
    else:
        safe_url = quote(article_url, safe='/') # safe='/' 기호는 그대로 유지
    return safe_url


def get_links(article_url):
    safe_url = get_safe_url(article_url)
    wiki_url = 'https://en.wikipedia.org' + safe_url
    urlrequest = Request(wiki_url, headers={'User-Agent': 'Mozilla/5.0'})
    html = urlopen(urlrequest)
    bs = BeautifulSoup(html, 'html.parser')
    bodyContent = bs.find('div', {'id': 'bodyContent'})
    wiki_url = bodyContent.find_all('a', {'rel': 'mw:WikiLink'})
    return wiki_url

start_url = '/wiki/Kevin_Bacon'
links = get_links(start_url)
while len(links) > 0:
    rand_index = random.randint(0, len(links) - 1)
    article = links[rand_index]['href']
    pattern = r'^(https?:)?(//)?en\.wikipedia\.org'
    new_article = re.sub(pattern, '', article)
    print(new_article)
    bad_chars = [':', '&', '=']
    if not any(char in new_article for char in bad_chars):
        links = get_links(new_article)
    else:
        links.pop(rand_index) # bad_chars가 포함된 url을 삭제