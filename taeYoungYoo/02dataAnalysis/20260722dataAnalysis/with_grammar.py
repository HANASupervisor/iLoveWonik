with open('test.txt', 'w', encoding='utf-8') as f:
    f.write('with를 이용한 파일 저장 실습\n')
    f.write('newline 문자 사용. \n')
    f.write('파일 저장 완료\n')

with open('test.txt', 'r', encoding='utf-8') as f:
    for line in f:
        print(line.rstrip())

# 한번에 모든 라인 읽어오기, 리스트 형태로 반환함
with open('test.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    print(lines)