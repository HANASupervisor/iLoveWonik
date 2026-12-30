import re

# Step 1. Raw Text
text = "   NLP는 정말 재미있습니다!!!3"

print('Raw Text:', repr(text))

# 양쪽 공백 날려라
text = text.strip()
print('Strip 후:', repr(text))

# 한글, 영어, 숫자, 공백 제외하고는 전부 지워라
text = re.sub(pattern=r"[^가-힣a-zA-Z0-9\s]",
              repl="",
              string=text)

# 특수문자 제거후
print('특수문자 제거후:', repr(text))

text = re.sub(pattern=r'\s+',
              repl=' ',
              string=text)

print('공백 정리후 :', repr(text))
print('Clean Text:', text)