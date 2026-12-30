from urllib.request import urlopen
from bs4 import BeautifulSoup

html = urlopen('https://www.daangn.com/hot_articles')
soup = BeautifulSoup(html, 'html.parser')

print(type(html))
print(html.read())

print(type(soup))
print(soup)
