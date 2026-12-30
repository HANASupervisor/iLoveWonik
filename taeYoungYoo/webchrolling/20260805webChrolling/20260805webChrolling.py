html_example = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BeautifulSoup 활용</title>
</head>
<body>
    <h1 id="heading">Heading 1</h1>
    <p>Paragraph</p>
    <span class="red">BeautifulSoup Library Examples!</span>
    <div id="link">
        <a class="external_link external_link2" href="www.google.com">google</a>
        <div id="class1">
            <p id="first">class1's first paragraph</p>
            <a class="external_link" href="www.naver.com">naver</a>

            <p id="second">class1's second paragraph</p>
            <a class="internal_link" href="/pages/page1.html">Page1</a>
            <p id="third">class1's third paragraph</p>
        </div>
    </div>
    <div id="text_id2">
        Example page
        <p>g</p>
    </div>
    <h1 id="footer">Footer</h1>
</body>
</html>
'''

from bs4 import BeautifulSoup
soup = BeautifulSoup(html_example, 'html.parser')
head = soup.select_one('head')
# print(head)
# print('head.text:', head.text.strip())

h1 = soup.select_one('h1')
print(h1)

# h1 태그의 id가 footer인 항목 추출
footer = soup.select_one('h1#footer')
print(footer)

class_link = soup.select_one('a.internal_link')
print(class_link)

print(class_link.text)
print(class_link['href'])


# 계층적 접근
link1 = soup.select_one('#link > a')
print(link1)

# find 함수와 비교
link_find = soup.find('div', {'id': 'link'})

external_link = link_find.find('a', {'class': 'external_link'})
print('find external_link:', external_link)


link2 = soup.select_one('div#class1 p#second')
print(link2)
print(link2.text)

internal_link = soup.select_one('div#link a.internal_link')
print(internal_link['href'])
print(internal_link.text)

# 긁던중에 매크로라고 판단해서 막는거는 어떻게하는거임?
# 토큰을 확인해서 무료사용자면 사용가능한 api 요청한도를 정하는것
link2 = soup.select_one('div#link > p#second')
print(f'link2: {link2}')

# 자식 관계는 자손 관계에 포함
link3 = soup.select_one('div#class1 > p#second')
print(f'link3: {link3}')

link4 = soup.select_one('div#class1 p#second')
print(f'link4: {link4}')


h1_all = soup.select('h1')
print('h1_all:', h1_all)

# html문서의 모든 <a> 태그의 href 값 추출
url_links = soup.select('a')
for link in url_links:
    print(link['href'])

# div#class1dml a태그 검색한 후 url추출
div_urls = soup.select('div#class1 > a')

print(div_urls)
print(div_urls[0]['href'])

div_urls2 = soup.select('div#class1 a')
print(div_urls2)

# 여러 항목 검색하기
# <h1 id='heading'>과 <h1 id='footer'> 항목 가져오기
h1 = soup.select('#heading, #footer')
print(h1)

# a태그의 class 속성값이 external_link와 internal_link인 a태그를 모두 검색
url_links = soup.select('a.external_link, a.internal_link')
print(url_links)