# selenium이란 무엇인가
# selenium이란 서버에서 너 매크로지? 너 밴! 들어오지마
# 이거했을때 나 사람인데? 라고 신분증 내미는거임
# 그렇다면 requests와 selenium은 어떤 차이를 갖고있는가
# 지금부터 하나 보여주겠다. 
# 교수님께서 말씀하신 교보문고 크롤링 바로 들어간다
import requests
from bs4 import BeautifulSoup


from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

# # 1. 교보문고 크롤링
# url = 'https://product.kyobobook.co.kr/'
# response = requests.get(url)
# print(response.status_code) # 200 성공이라는데? 껍데기만 왔네?
# print(response.text) # 왜 안에 아무것도 없지?




# # 2. 그럼 이제 고급스킬 하나 넣어본다
# url = 'https://product.kyobobook.co.kr/'

# header = {
#     'User-Agent': 'Mozilla/5.0'
# }

# response = requests.get(url, headers=header)
# print(response.status_code) # 200 성공이라는데? 껍데기만 왔네?
# print(response.text) # 껍데기만 들어있고 안에는 아무것도 없네? 

# # 나 분명 교수님이 시키는 대로 requests 함수 잘짰는데 ㅠㅠ
# # 열심히했는데 왜 원하는대로 안나오지?




# # 친구들 도와줘!
# # 삐빅 크롤링 마스터 등장!
# # 지금부터 서영이의 문제를 해결해줄거에요
# # 셀레니움은 프론트엔드 코드를 실행해서 이 문제를 해결한답니다!. 
# # 긴말없이 바로 브라우저에서 보여드릴게요(유태영 넘겨)
# # 네 브라우저라면 html 태그들을 실행해서 화면을 보여야하는데 매크로는 그냥 코드 받고 끝나죠? 그걸 서버가 감지해서 봇이라고 먹여버리는 로직을 쓰죠
# # 그럼 이걸 어떻게 우회할수 있을까요? 바로 셀레니움으로 가짜 크롬브라우저를 만들어서 그걸로 서버로부터받은 html코드를 실행하는거죠. 그럼 서버는 진짜 사람이라고 생각하는 그런로직
# # 어떤가요? 신기하죠?
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import time


# url = 'https://product.kyobobook.co.kr/'

# driver = webdriver.Chrome()
# driver.get(url)

# wait = WebDriverWait(driver, 10)


# selectors = (
#     'body > div.relative.min-w-\[1440px\].__variable_f21bbb > main > div > section > div > div > section > div:nth-child(4) > div.grid.gap-6 > div:nth-child(1) > div > div.flex.flex-col.gap-6 > div.w-full.overflow-hidden > div > div:nth-child(1) > div > div > div:nth-child(1) > div.w-full > a',
#     'body > div.relative.min-w-\[1440px\].__variable_f21bbb > main > div > section > div > div > section > div:nth-child(4) > div:nth-child(3) > div > div > div.grid.w-full.gap-6.grid-cols-6 > div:nth-child(1) > div > div > div.flex.w-full.flex-col.gap-0\.5 > div.w-full > a',
#     'body > div.relative.min-w-\[1440px\].__variable_f21bbb > main > div > section > div > div > section > div:nth-child(4) > div:nth-child(3) > div > div > div.grid.w-full.gap-6.grid-cols-6 > div:nth-child(2) > div > div > div.flex.w-full.flex-col.gap-0\.5 > div.w-full > a',
#     'body > div.relative.min-w-\[1440px\].__variable_f21bbb > main > div > section > div > div > section > div:nth-child(4) > div:nth-child(3) > div > div > div.grid.w-full.gap-6.grid-cols-6 > div:nth-child(3) > div > div > div.flex.w-full.flex-col.gap-0\.5 > div.w-full > a',
#     'body > div.relative.min-w-\[1440px\].__variable_f21bbb > main > div > section > div > div > section > div:nth-child(4) > div:nth-child(3) > div > div > div.grid.w-full.gap-6.grid-cols-6 > div:nth-child(4) > div > div > div.flex.w-full.flex-col.gap-0\.5 > div.w-full > a',
#     'body > div.relative.min-w-\[1440px\].__variable_f21bbb > main > div > section > div > div > section > div:nth-child(4) > div:nth-child(3) > div > div > div.grid.w-full.gap-6.grid-cols-6 > div:nth-child(5) > div > div > div.flex.w-full.flex-col.gap-0\.5 > div.w-full > a'
# )

# title_list = []
# for selector in selectors:
#     element = wait.until(
#         EC.presence_of_element_located(
#             (By.CSS_SELECTOR, selector)
#         )
#     )
#     title_list.append(element)

# for title in title_list:
#     print(title.text.strip())






# 번외편: 그렇다면 교수님의 방법대로는 교보문고를 크롤링하는것이 불가능한가...
# 응 아니야
# 가능해 
# 지금부터 보여주겠다
# 2. 그럼 이제 고급스킬 하나 넣어본다
import requests
from bs4 import BeautifulSoup
url = 'https://store.kyobobook.co.kr/api/gw/store/category/corner/contents?cornerNum=2636&termlDvsnCode=002'

header = {
    'Cookie': 'RB_PCID=1785593834104877549; _kmpid=km|kyobobook.co.kr|1785593834143|bcc8a1ea-6516-4b2f-8708-079dbf2d8abe; tbid=bfafd902-282e-493b-bd5a-2911c755b0c0; EG_GUID=73c521a3-3b42-4cc8-9e4f-72f94747edfd; _fbp=fb.2.1785593834235.773874705462879863; _twpid=tw.1785593834409.699663646768522377; _ga=GA1.1.302139094.1785593834; _dfn__3tt2w9=20oQ2HbRkHh2bmZdHJVDc55HXsrPb2kXZHR4RhuhOlmpMrb/+BFwLhD+dA2vVOSO6fbI2YXDoehayUCxPJ9t2YidLeGnt77S93cWBHGjomZn7+W/K2Uixjbfx96evrBwF/0sE5rbgvpaIYwZtooFKythcrE+x70NbC9HovYb5oPcYfUjuxR1TbU6vKfwPjxrGOX9bzJGTUfpAKpx0hTW/i60vbGeBCCnZPdp1BRxu5tcX4fcShAgYmYU/U5qbtu9GzKEq58btJi6qU8Swln/RfDMWJtfv63hk8N4VZqOYl12s6UTev1s25Eq6tpiftMKTacK9qJoHJ9z/LBMmupqkPTPD8hA9c9jWwEAxjht8f+bY5NzWFbGjLQjmeeFIenpPrFSMewJJMcpQo+o61TI2936YEdXV3tBVGjpNI0vMC/hW4Bu6qvELrrKBhuErZFzci49Gq2OU0pS4V9oxPNWo5Rfntmzc4eqLhjHuNTmvMZEXlROcGfdrDPhW8Hw3XgSr1NvCs+w8EWnS9HilRGrw/od/8wpm8qI8d8AnbF0coRppmbMA5AD9J5Dki2s2mRNsN6vkYkXpo9Z5SNWElVBrfSUCYCdfWCdVP9yulPvwbXrAJblSXXg9NT6KqFxpR0Guo2xo3ma+EwHZfLs7ULkIg==; rc-cont=p.POD.S000213184393_p.KOR.S000001913217; _clck=pewhfk%5E2%5Eg8b%5E0%5E2404; 3edaaa6ee046e7fafa20f0703dc503d2=353e28c38c7f04219832680bd73e8df3; _fwb=217xrEhxvFfehsHb8OsHSx8.1785845037769; _fcOM={"k":"8b1c6da34067b636-51b80c2e19f2c4064ce-4c49","i":"222.103.136.196.2926","r":1785845039590}; recentSch=%EB%8B%AC%EB%9F%AC%ED%8C%A8%EA%B6%8C%24%5E%7C08.04%24%7C; shtm=%EB%8B%AC%EB%9F%AC%ED%8C%A8%EA%B6%8C; _fwb=3338TFpUteecfNSPimcWid.1785845703539; __rtbh.lid=%7B%22eventType%22%3A%22lid%22%2C%22id%22%3A%22M93GjwQSdZOMZryqPP6d%22%2C%22expiryDate%22%3A%222027-08-04T12%3A39%3A11.432Z%22%7D; wcs_bt=undefined:1785847151|undefined:1785845037; _clsk=11bfhw7%5E1785847152195%5E6%5E1%5Ej.clarity.ms%2Fcollect; __rtbh.uid=%7B%22eventType%22%3A%22uid%22%2C%22id%22%3A%22unknown%22%2C%22expiryDate%22%3A%222027-08-04T12%3A39%3A12.723Z%22%7D; _ga_CQHKV7VZV7=GS2.1.s1785845024$o2$g1$t1785847884$j60$l0$h0',
    'User-Agent': 'Mozilla/5.0',
    'X-Api-Gw-Key': 'eyJhbGciOiJkaXIiLCJlbmMiOiJBMjU2R0NNIn0..dD0yAE6IjlIa87-B.ZDOz8tV30A8tgHC8TE82cTi9eAPuH2QSdBE6z5gBCSsWAMWIdPdorJjpZ7uQMs2ukZB6wNsdfnl9ljqDH9Ya3RGhzFv1AwizlY4QrFy9K2r_J8El9d5MljpLpy2boeLqrowmgAEz.fr2FQu2UAzKtdczs9s6B2w',
    'Host': 'store.kyobobook.co.kr',
    'Referer': 'https://store.kyobobook.co.kr/category/domestic'
}

response = requests.get(url, headers=header)
print(response.status_code) 
print(response.text) 