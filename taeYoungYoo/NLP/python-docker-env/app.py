import pandas as pd
import time 

second = 200
for idx in range(second):
    print(f"{second-idx}초 후에 Python 분석 환경이 실행됩니다.")
    time.sleep(1)

print("Python 분석 환경 실행완료!")
print("pandas version :", pd.__version__)