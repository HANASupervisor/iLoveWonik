# # import matplotlib.pyplot as plt
# # help(plt.plot)

# # lambda 연습
# msg = 'The health know not of their health, but only the sick'
# sorted_list = sorted(msg.split(), key=str.lower)
# print(sorted_list)

# descending_sorted_list = sorted(msg.split(), key=len, reverse=True)
# print(descending_sorted_list)


# # lambda 함수를 이용한 다중 정렬 기준 설정
# # 1순위: 문자열의 길이, 2순위: 알파벳 소문자 사전순서
# # key=lambda x: 1순위, 2순위, ...
# msg = 'The health know not of their health, but only the sick'
# msg_list = msg.split()
# print(msg_list)

# # 소문자 기준 오름차순 정렬
# sorted_list = sorted(msg_list, key=lambda w: w.lower())
# print(f"소문자 기준 정렬: {sorted_list}")

# # 1순위: 문자열 길이, 2순위: 소문자 기준 사전 순서
# sorted_list = sorted(msg_list, key=lambda w: (len(w), w.lower()))
# print(sorted_list)


# # key 매개변수에 lambda 사용
# students = [('Alice', 3.9, 20160303),
#             ('Charlie', 3.0, 20160302),
#             ('Bob', 4.3, 20160301)]

# print(students[2])
# # 학번(students[2])을 기준으로 오름차순 정렬
# sorted_students1 = sorted(students, key=lambda s: s[2])
# print(sorted_students1)

# # 학점(students[1])을 기준으로 내림차순 정렬
# sorted_students2 = sorted(students, key=lambda s: s[1], reverse=True)
# print(sorted_students2)


# # 리스트/튜플 다중 정렬 기준 설정
# students = [('Kim', 90, 80),
#             ('Lee', 90, 70),
#             ('Park', 80, 90),



#             ('Choi', 90, 70)]

# sorted_list = sorted(students, key=lambda s: (-s[1],
#                                                 s[2],
#                                                 s[0]))
# print(sorted_list)




# # 람다식을 활용한 객체 정렬
# # 객체 리스트의 정렬 기준 설정
# class Student:
#     def __init__(self, name, grade, number):
#         self.name = name
#         self.grade = grade
#         self.number = number

#     def __repr__(self):
#         return f"({self.name}, {self.grade}, {self.number})" # 객체를 문자열로 표현하는 함수
    

# # Student 객체 리스트 생성
# students = [Student('홍길동', 3.9, 20240303),
#             Student('김유신', 3.0, 20240302),
#             Student('박문수', 4.3, 20240301)]

# print(students[0]) # Student 객체 출력
#                     # Student 클래스에 __repr__()에 정의된 형태로 출력

# sorted_list = sorted(students, key=lambda s: s.name)
# print(sorted_list)


# # apply(함수명) 함수에 일반함수 적용
# import numpy as np
# import pandas as pd

# df = pd.DataFrame([[1,2],[3,4],[5,6]], columns=['A', 'B'])
# print(df)

# def plus_one(x):
#     return x + 1

# print(df['A'].apply(plus_one))

# # apply 함수에 lambda 함수 적용
# # apply(lambda함수)

# # 컬럼['A']에 lambda 함수 적용
# df['A'] = df['A'].apply(lambda x: x + 1)
# print(df)

# df = df.apply(lambda x: x + 1)
# print(df)


################## map 함수 활용 ################
def square(n):
    return n*n

mylist = [1, 2, 3, 4, 5]
result = list(map(square, mylist))
print(result)

int_list = list(map(int, input().split()))
print(int_list)


################### lambda 함수 ############################
d = {
    'a': 1,
    'b': 2
}

# map의 첫 번째 파라미터 function은 람다함수로 대체
values = map(lambda key: d[key], d.keys())
print(list(values))


# 3, 6, 9 게임
list_369 = list(
    map(func=lambda x: '짝'
                        if (x % 3 == 0)
                        else x,
        iterable=range(1, 10))
)
print(list_369)