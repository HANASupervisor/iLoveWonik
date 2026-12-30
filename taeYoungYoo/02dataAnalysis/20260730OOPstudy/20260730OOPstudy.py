# 
class Counter:
    def __init__(self):
        print('counter 생성자 호출')
        self.count = 0
        self.operation = '초기화'

    def increment(self):
        sum = 0 # 지역 변수 이러면 외부에서 조회가 안됨.
        print(self.operation)
        self.count += 1


    def reset(self):
        self.count = 0

    def get(self):
        return self.count

a = Counter()

print(a.operation)
a.increment()
print('카운터 a의 값은', a.count)




class Counter:
    def __init__(self, init_value = 0):
        self.count = init_value
        self.increment() # 클래스 내부의 메서드를 호출할때 self.메서드이름() 사용

    def increment(self):
        self.count += 1


    def show(self):
        s = '현재 설정값'
        print(s, self.count)



