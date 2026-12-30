from urllib.request import urlopen, Request
import pandas as pd

url = 'https://en.wikipedia.org/wiki/Comparison_of_text_editors'
headers={
    'User-Agent': 'Mozilla/5.0'
}
urlrequest = Request(url, headers)
html = urlopen(urlrequest)

# df.droplevel(level=0) 대신에 header=인덱스 사용
# 해당 url에 2개의 테이블 존재: match는 첫 번째 테이블 구분 용도
editor_table = pd.read_html(html, match='Developer', header=1)

table_df = pd.DataFrame(data=editor_table[0])
print(table_df.columns)
print('-' * 50)
print(table_df.head())