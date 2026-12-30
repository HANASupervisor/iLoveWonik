# from selenium import webdriver
# import time 

# driver = webdriver.Chrome()
# driver.get("https://www.selenium.dev/selenium/web/web-form.html")

# print(f'title: {driver.title}') # driver의 제목 긁는다.
# print(driver.page_source) # 전체 html문서 데이터를 가지고있음
# time.sleep(5) # 5초동안 정지
# driver.quit() # 드라이버 닫기


# selenium API: element 접근 예제 
from selenium import webdriver
from selenium.webdriver.common.by import By
import time 

# driver = webdriver.Chrome()
# driver.get('http://www.pythonscraping.com/pages/warandpeace.html')
# driver.implicitly_wait(5) # 사이트 로드하고 로드가 완료될때까지 최대 5초동안 기다려라


# # find_element(By.CLASS_NAME, '클래스이름'): 하나의 클래스 이름 검색
# name = driver.find_element(By.CLASS_NAME, 'green')
# print(name.text)

# print('-' * 20)

# # find_elements(By.CLASS_NAME, '클래스 이름'): 해당 클래스 이름을 모두 검색
# name_list = driver.find_elements(By.CLASS_NAME, 'green')
# for name in name_list:
#     print(name.text)

# time.sleep(3)
# driver.quit()

# # 네이버 자동 검색 및 검색 결과 크롤링 #3: 소스 코드 1
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys # 엔터키 기능
# import time

# driver = webdriver.Chrome()
# driver.implicitly_wait(5) # 눈치껏 최대 5초 대기 세팅

# # 1. 네이버 메인 접속
# driver.get('https://www.naver.com')

# # 2. 검색창 찾아서 '인공지능' 입력 후 엔터(ENTER) 입력
# search_box = driver.find_element(By.CSS_SELECTOR, '#query')
# search_box.send_keys('인공지능')
# search_box.send_keys(Keys.ENTER) # 엔터키 입력

# time.sleep(2) # 검색겨로가 로딩 대기

# search_results = driver.find_elements(By.CSS_SELECTOR, 'li.lst.js-hover-item')
# print(f'검색 결과: {len(search_results)}')


# for idx, item in enumerate(search_results):
#     title = item.find_element(By.CSS_SELECTOR, '.lnk_tit')
#     desc = item.find_element(By.CSS_SELECTOR, '.desc_area')
#     print(f"[{idx + 1}] {title.text}")
#     print(f": {desc.text}")

# driver.quit()

# # 영어 검색하는 경우
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time

# driver = webdriver.Chrome()
# query = 'ChatGPT'
# url = f"https://search.naver.com/search.naver?where=blog&ssc=tab.blog.all&sm=tab_jum&query={query}"
# driver.get(url)

# time.sleep(3)

# blog_titles = driver.find_elements(By.CSS_SELECTOR, 'span.sds-comps-text-type-headline1') # span태그의 여러 class 속성값중 하나 사용
# blog_contents = driver.find_elements(By.CSS_SELECTOR, 'span.sds-comps-text.sds-comps-text-type-body1')
# print(f"수집된 블로그 개수: {len(blog_titles)}개")
# print("=" * 80)
# for i in range(min(len(blog_titles), len(blog_contents))):
#     title = blog_titles[i].text
#     content = blog_contents[i].text
#     print(f"[{i + 1}] 제목: {title}")
#     print(f" 설명: {content}")
#     print("-" * 80)

# driver.quit()



######################### 검색어가 한글인 경우 #################################
from selenium import webdriver
from selenium.webdriver.common.by import By
from urllib.parse import quote
import time

driver = webdriver.Chrome()
query = quote('챗지피티')
url = f"https://search.naver.com/search.naver?where=blog&ssc=tab.blog.all&sm=tab_jum&query={query}"
driver.get(url)

time.sleep(3)

blog_titles = driver.find_elements(By.CSS_SELECTOR, 'span.sds-comps-text-type-headline1') # span태그의 여러 class 속성값중 하나 사용
blog_contents = driver.find_elements(By.CSS_SELECTOR, 'span.sds-comps-text.sds-comps-text-type-body1')
print(f"수집된 블로그 개수: {len(blog_titles)}개")
print("=" * 80)
for i in range(min(len(blog_titles), len(blog_contents))):
    title = blog_titles[i].text
    content = blog_contents[i].text
    print(f"[{i + 1}] 제목: {title}")
    print(f" 설명: {content}")
    print("-" * 80)

driver.quit()