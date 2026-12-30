# 거북이 클래스
import random


class Tortoise():
    def __init__(self): 
        
        # 거북이의 현재위치
        self.turtle_location = 0
        self.status = None

    # 거북이의 무빙
    def moving(self):
        # 거북이 주사위
        self.rand_num = random.randint(1, 10)
        if 1 <= self.rand_num <= 5:
            self.turtle_location += 3
            self.status = 'Fast Walk'

        elif 6 <= self.rand_num <= 7:
            self.turtle_location -=6
            self.status = 'Slip'

        elif 8 <= self.rand_num <= 10:
            self.turtle_location += 1
            self.status = 'Slow Walk'


    # 만약 토끼의 위치가 0보다 작으면 0에서 멈춘다.
    def stop(self):
        if self.turtle_location < 0:
            self.turtle_location = 0
            return self.turtle_location
        # 토끼가 먼저 도착해도 반환한다.
        elif self.turtle_location >= 50:
            self.turtle_location= 50
            return self.turtle_location