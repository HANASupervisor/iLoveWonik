# class Circle:
#     pi = 3.14
#     # 생성자 메서드
#     def __init__(self, radius):
#         self.radius = radius
#
#
# # 인스턴스 생성
# c1 = Circle(1)
# c2 = Circle(5)
#
# # 인스턴스 변수 속성
# print(c1.radius)
# print(c2.radius)
#
# # 클래스 변수 속성
# print(c1.pi)
# print(c2.pi)
#
# c1.pi = 100
# print(c1.pi)
# print(c2.pi)
#
# # 인스턴스 메서드
# # 클래스로부터 생성된 각 인스턴스
# print(str.upper('abc'))
#
#
#
# class Counter:
#     def __init__(self):
#         self.count = 0
#
#     def  increment(self):
#         self.count += 1
#
# c = Counter()
# print(c.count)
# c.increment()
# print(c.count)


# #
# class Person:
#     def __init__(self, name):
#         self.name = name
#         print('인스턴스가 생성되었습니다.')
#
#     def greeting(self):
#         print(f'안녕하세요 {self.name}입니다')
#
# person1 = Person('지민')
# person1.greeting()
# Person.greeting(person1)
#
#
# class Person:
#     population = 0
#
#     def __init__(self):
#         self.name = name
#
#     @classmethod
#     def increase_population(cls):
#         cls.population


class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b

math = MathUtils()
print(math.add(1,2))


