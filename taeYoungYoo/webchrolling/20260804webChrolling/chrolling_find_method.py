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


# print(soup.find('div'))
# print(soup.find_all('div'))

# print(soup.find('div', {'id': 'text_id2'}))

div_text = soup.find('div', {'id': 'text_id2'})
print(div_text.text) # text로하면 태그안에 있는 값도 같이 뽑아서 내지만 
print(div_text.string) # <div> 태그 내부에 한 개 이상의 child 태그를 가지면 None 리턴
# 그래서 text가 더 안전한 방법임.

href_link = soup.find('a', {'class': 'internal_link'}) # 딕셔너리 형태
href_link = soup.find('a', class_='internal_link') # class_ 사용: class는 파이썬 예약어

print(href_link)
print(href_link['href'])
print(href_link.get('href'))
print(href_link.text)


# find()함수 활용
# href 속성의 값이 'www.google.com'인 항목 검색
href_value = soup.find(attrs={'href': 'www.google.com'})
href_value = soup.find('a', attrs={'href': 'www.google.com'})

# attrs는 생략이 가능하다
print(soup.find('a', {'href': 'www.google.com'}))

print('href_value: ', href_value)
print(href_value['href'])
print(href_value.text)


# find() 함수
# span 태그의 속성 가져오기
span_tag = soup.find('span')

print(f'span_tag: {span_tag}')
print(f'attrs: {span_tag.attrs}')
print(f'value: {span_tag.attrs['class']}')
print(f'value: {span_tag['class']}')
print(f'text: {span_tag.text}')