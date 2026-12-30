# AI Agent Day 1 - Part 3
# Mini 실습 ③ Current Time Tool 실행

from datetime import datetime
import time


# 1. Current Time 함수 정의
def get_current_time():
    """
    현재 날짜와 시간을 문자열로 반환
    """
    now = datetime.now()

    return now.strftime(
        "현재 시간: %Y-%m-%d %H:%M:%S"
    )


# 2. 첫 번째 실행
print("=== Current Time Tool 실행 ===")

result = get_current_time()
print(result)


# 3. 반환값 타입 확인
print("\n=== Return Value 확인 ===")

print("반환값:", result)
print("반환 타입:", type(result))


# 4. 반복 실행
print("\n=== 반복 실행 ===")

for i in range(3):
    print(
        f"{i + 1}번째 실행:",
        get_current_time()
    )

    if i < 2:
        time.sleep(3)


# 5. 날짜와 시간 분리 출력
print("\n=== 날짜 / 시간 확인 ===")

now = datetime.now()

print(
    "날짜:",
    now.strftime("%Y-%m-%d")
)

print(
    "시간:",
    now.strftime("%H:%M:%S")
)

print(
    "요일:",
    now.strftime("%A")
)