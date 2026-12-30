import numpy as np

# 1차원 벡터의 내적: 두 배열을 곱하여 하나의 숫자로  만드는 연산
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

c = np.dot(a, b)
print(c)


# 2차원 행렬의 곱(dot(), @연산, matmul() 연산 결과 동일)
A = np.array([[1, 2],
             [3, 4]])

B = np.array([[5, 6],
              [7, 8]])

print('np.dot(A, B)')
print(np.dot(A, B))

print('A @ B')
print(A @ B)

print('np.matmul(A,B)')
print(np.matmul(A,B))


# dotproduct와 matmul의 차이를 알아야한다.
import numpy as np

A = np.array([
    [[1, 2],
     [3, 4]],

    [[5, 6],
     [7, 8]]
])

B = np.array([
    [[9, 10],
     [11, 12]],

    [[13, 14],
     [15, 16]]
])

print('np.dot(A, B)')
print(np.dot(A, B))


# Outer product(외적)
# 두 벡터(1차원)를 이용하여 새로운 행렬을 만드는 연산: 모든 가능한 곱셈 조합을 계산
# 두 벡터를 결합하여 새로운 차원의 데이터를 생성하는데 사용

# 벡터의 외적
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# 외적 계산
outer_product = np.outer(a, b)
print('외적 결과:')
print(outer_product)


# 행렬 A의 전치행렬 만들기
A = np.array([[1, 2, 3],
              [4, 5, 6]])
print(A)
print('-' * 50)

# 방법 1 .T쓰기
print('전치행렬 A.T')
trans_a = A.T
print(trans_a)
print(f'A.T.shape: {trans_a.shape}')
print('-' * 20)

# 방법 2: transpose함수 사용
print('np.transpose(A)')
print(np.transpose(A))


# 역행렬의 의미 공부하기
matrix = np.array([[1, 2],
                   [3, 4]])

# 역행렬 계산
inv_matrix = np.linalg.inv(matrix)
print('원본 행렬:')
print(matrix)
print('역행렬')
print(inv_matrix)

# 역행렬이 존재하는지 확인(행렬식이 0이아님)
det_matrix = np.linalg.det(matrix)
print(f'행렬식: {det_matrix}')
if det_matrix == 0:
    print('역행렬이 존재하지않습니다.')
else:
    print('역행렬이 존재합니다.')


# 1차원 배열 정렬
arr = np.array([4, 2, 6, 5, 1, 3, 0])

# 정렬 (원본 유지)
sorted_arr = np.sort(arr)
print(sorted_arr)

# 원본 변경
arr.sort()
print(arr)

# 내림차순
desc_arr = np.sort(arr)[::-1]
print(desc_arr)
print(arr)


# 2차원 배열 정렬
arr2d = np.array([[3, 1, 6],
                  [0, 7, 4],
                  [5, 3, 2]])

# 행별 정렬
print('sort(axis=1)')
row_sorted = np.sort(arr2d, axis=1)
print(row_sorted)

# 열별 정렬(axis=0)
print('sort(axis=0)')
col_sorted = np.sort(arr2d, axis=0)
print(col_sorted)

# axis=None(1차원 배열로 변경 후 정렬)
print('sort(axis=None)')
none_sorted = np.sort(arr2d, axis=None)
print(none_sorted)


# argsort(array) 배열(array)의 요소를 정렬했을때의 정렬 전 배열의 인덱스를 반환
arr = np.array([4, 2, 3, 5, 1])
print(f'원본 배열: {arr}')

# 배열을 정렬할 때, 각 원소가 어디에 위치해야 되는지 알려줌
indices = np.argsort(arr)
print(f'정렬시 원소 인덱스: {indices}')

# indices로 배열 정렬 가능
print(f'배열 정렬: {arr[indices]}')

# 배열 정렬: np.sort()
print(f'배열 정렬: {np.sort(arr)}')

## 응용(custom)
arr=[3,2,6,21,3,121,1]
print(np.argmax(arr))
print(np.argsort(arr,descending=False))
print(np.argsort(arr,descending=True))

for i in np.argsort(arr,descending=True):
    print(arr[i])

# argsort() 활용: 기준 배열을 이용한 다른 배열 정렬
fruit_array = np.array(['Apple', 'Banana', 'Cherry', 'Grape','Kiwi'])
price_array = np.array([800, 1000, 900, 950, 700]) # 가격

desc_price = np.sort(price_array)[::-1]
print(f'가격 내림차순 정렬: {desc_price}')

# 정렬 인덱스 저장 ([::-1]를 붙일 경우 내림차순)
price_indices = np.argsort(price_array)[::-1]
print(price_indices)
print(fruit_array[price_indices])


# 배열 병합: vstack(), hstack()
a = np.array([[1, 2],
              [3, 4]])
b = np.array([[5, 6],
              [7, 8]])

# 수직 병합 (행 추가)
vstack_result = np.vstack([a, b])
print(vstack_result)
print('-' * 20)

# 수평 병합(열 추가)
hstack_result = np.hstack([a, b])
print(hstack_result)

# np.dstack(tuple)
# 깊이 방향(axis=2) 으로 배열을 쌓아 올림
# 병합할 축을 제외한 shape가 모두 동일해야 됨
# 튜플 형태로 배열 전달: (a, b)

# 1차원 배열 dstack((a,b))
# 내부적으로 3차원으로 reshape() 후 병합
# 1차원 배열(N, ) -> 3차원 (1, N, 1) 형태로 변환
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

result = np.dstack((arr1, arr2))
print(result)
print(result.shape)


# dstack으로 배열 변환한 상태에서 원래대로 복구하는 함수
arr1_copy1 = result[::0]
arr1_copy2 = result[::1]

print(f'1차원 배열로 바꾸기{arr1_copy1}')
print(arr1_copy2)

print(arr1_copy1.flatten())
print(arr1_copy2.flatten())