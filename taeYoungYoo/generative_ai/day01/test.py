class MyContext:
    def __enter__(self):
        print('시작')
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print('종료')

with MyContext() as ctx:
    print('작업 중')

