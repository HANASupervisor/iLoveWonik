import random
# 토끼 클래스
class Hare():
    def __init__(self):
        # 토끼의 현재위치
        self.rabbit_location = 0
        self.status = None

    # 토끼의 무빙
    def moving(self):
        # 토끼 주사위
        self.rand_num = random.randint(1, 10)
        if 1 <= self.rand_num <= 2:
            self.rabbit_location += 0
            self.status = 'Sleep'
        elif 3 <= self.rand_num <= 4:
            self.rabbit_location += 9
            self.status = 'Big Hop'
        elif self.rand_num == 5:
            self.rabbit_location -= 12
            self.status = 'Big Slip'
        elif 6 <= self.rand_num <= 8:
            self.rabbit_location += 1
            self.status = 'Small Hop'
        elif 9 <= self.rand_num <= 10:
            self.rabbit_location -= 2
            self.status = 'Small Slip'

    # 만약 토끼의 위치가 0보다 작으면 0에서 멈춘다.
    def stop(self):
        if self.rabbit_location < 0:
            self.rabbit_location = 0
            return self.rabbit_location
        # 토끼가 먼저 도착해도 반환한다.
        elif self.rabbit_location >= 50:
            self.rabbit_location= 50
            return self.rabbit_location
