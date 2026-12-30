# import pymysql

# conn = pymysql.connect(host='localhost', user='root', password='2101', database='sakila', charset='utf8')

# cur = conn.cursor()
# cur.execute('select * from language')

# desc = cur.description
# for i in range(len(desc)):
#     print(desc[i][0], end=' ')
# print()

# rows = cur.fetchall() # 모든 쿼리 결과를 가져옴.
# for data in rows:
#     print(data)
# print()

# cur.close()
# conn.close()


# inner join 내용
# import pymysql
# import pandas as pd


# conn = pymysql.connect(host='localhost', 
#                        user='root', 
#                        password='2101', 
#                        database='sakila', 
#                        charset='utf8')

# print(conn)

# cur = conn.cursor(pymysql.cursors.DictCursor) # 딕셔너리 형태로 결과를 가져옴.
# cur.execute('select * from language')
# rows = cur.fetchall()

# language_df = pd.DataFrame(rows).set_index('language_id') # language_id를 인덱스로 설정
# print(language_df)
# print()

# print(language_df['name'])
# cur.close()
# conn.close()


# # 복잡한 쿼리 실행
# import pymysql
# import pandas as pd

# # mysql 연결
# conn = pymysql.connect(host='localhost',
#                        user='root',
#                        password='2101',
#                        database='sakila',
#                        charset='utf8')

# # cur 객체를 어떻게 받을지 자료구조형 선택하기
# cur = conn.cursor(pymysql.cursors.DictCursor)

# # SQL 쿼리문 작성
# query = """
# SELECT c.first_name, c.last_name, c.email
# FROM customer as c
#     INNER JOIN rental as r
#     ON c.customer_id = r.customer_id
# WHERE date(r.rental_date)='%s'
# """

# # 쿼리 날려
# cur.execute(query, '2005-06-14')

# # 쿼리로 얼만큼 긁을지 범위 정해
# rows = cur.fetchall()
# # 데이터 프레임으로 바꿔
# result_df = pd.DataFrame(rows)
# # 데이터 프레임 출력해
# print(result_df)
# cur.close()
# conn.close()


# 테이블 생성
# sqlclass_db 내부에 employee 테이블 생성
# import pymysql

# def create_table(conn, cur):
#     try:
#         query1 = 'DROP TABLE IF EXISTS employee'
#         query2 = """
#         CREATE TABLE employee (
#             name varchar(10),
#             office smallint,
#             region varchar(10)
#         )
#         """
#         cur.execute(query1)
#         cur.execute(query2)
#         conn.commit()
#         print('Table 생성 완료')
#     except Exception as e:
#         print(e)


# def main():
    # conn = pymysql.connect(host='localhost',
    #                        user='root',
    #                        password='2101',
    #                        database='sqlclass_db',
    #                        charset='utf8')
#     cur = conn.cursor()
#     # 테이블 생성 함수 호출
#     create_table(conn, cur)
#     # 연결 종료
#     cur.close()
#     conn.close()

# if __name__ == '__main__':
#     main()

# # 데이터 추가: insert 예제
# import pymysql

# conn = pymysql.connect(host='localhost',
#                            user='root',
#                            password='2101',
#                            database='sqlclass_db',
#                            charset='utf8')

# curs = conn.cursor()
# sql = """INSERT INTO employee (name, office, region) 
# VALUES (%s, %s, %s)
# """

# curs.execute(sql, ('홍길동', 1, '서울'))
# curs.execute(sql, ('이연수', 2, '서울'))

# print('Insert 완료')

# curs.execute('SELECT * FROM employee')
# rows = curs.fetchall() # 모든 데이터를 가져옴
# print(rows)

# curs.close()
# conn.close()


# # 데이터 추가: executemany(): 여러개의 tuple 데이터를 처리
# import pymysql

# conn = pymysql.connect(host='localhost',
#                            user='root',
#                            password='2101',
#                            database='sqlclass_db',
#                            charset='utf8')

# curs = conn.cursor()
# sql = """INSERT INTO employee (name, office, region) 
# VALUES (%s, %s, %s)
# """

# data = (
#     ('홍진우', 1, '서울'),
#     ('강지수', 2, '부산'),
#     ('김청진', 1, '대구')
# )

# curs.executemany(sql, data)
# print('Insert 완료')
# conn.commit() # 커밋을 해야 실제로 DB에 반영됨
# print('executemany() 완료')

# curs.close()
# conn.close()



# UPDATE, DELETE
import pymysql
conn = pymysql.connect(host='localhost',
                       user='root',
                       password='2101',
                       database='sqlclass_db',
                       charset='utf8')

curs = conn.cursor()
sql = """
    UPDATE employee
    SET region = '서울특별시'
    WHERE region = '서울
"""

curs.execute(sql)
print('update 완료')

sql = "DELETE FROM employee WHERE name='%s'"
curs.execute(sql, '홍길동')
print('delete 홍길동')
conn.commit()
curs.close()
conn.close()