import hare
import tortoise
import time


print('T(0:Ready)')
print('H(0:Ready)')

print('-' * 50)
input('경주를 시작하려면 Enter키를 누르세요.')


rabbit = hare.Hare()
turtle = tortoise.Tortoise()

while True:
    print('-' * 50)

    # 1. 이동
    turtle.moving()
    rabbit.moving()
    time.sleep(0.5)

    # 2. 위치가 0 미만이거나 50 이상이면 보정
    turtle.stop()
    rabbit.stop()
    
    print(f"{' ' * turtle.turtle_location}T({turtle.turtle_location}:{turtle.status})")
    print(f"{' ' * rabbit.rabbit_location}H({rabbit.rabbit_location}:{rabbit.status})")

    if turtle.turtle_location >= 50 and rabbit.rabbit_location >= 50:
        print('Even Game')
        print('-' * 50)
        break
    elif turtle.turtle_location >= 50:
        print(f'Tortoise Wins! (Tortoise: {turtle.turtle_location}, Hare: {rabbit.rabbit_location})')
        print('-' * 50)
        break
    elif rabbit.rabbit_location >= 50:
        print(f'Hare Wins! (Tortoise: {turtle.turtle_location}, Hare: {rabbit.rabbit_location})')
        print('-' * 50)
        break