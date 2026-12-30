# 1차원 배열 dstack((a,b))
# 내부적으로 3차원으로 reshape() 후 병합
# 1차원 배열(N, ) -> 3차원 (1, N, 1) 형태로 변환
import numpy as np

arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

result = np.dstack((arr1, arr2))
print(result)
print(result.shape)


# dstack으로 배열 변환한 상태에서 원래대로 복구하는 함수
arr1_copy1 = result[:,:,0]
arr1_copy2 = result[:,:,1]

print(f'1차원 배열로 바꾸기{arr1_copy1}')
print(arr1_copy2)

print(arr1_copy1.flatten())
print(arr1_copy2.flatten())



import numpy as np

arr1 = np.array([[1, 2, 3],
                 [4, 5, 6]])

arr2 = np.array([[10, 20, 30],
                 [40, 50, 60]])

print(arr1.shape)
print(arr2.shape)

# np.dstack() 실행
result = np.dstack((arr1, arr2))
print('====np.dstack 결과====')
print(result)
print(result.shape)

# (row, col, depth) => (depth, row, col) idx순서로는 (2, 0, 1)
print(result.transpose(2,0,1))

# 2차원 배열 복원: dstack() 연산 결과로부터 원본 배열 복원
print('배열 arr1:')
print(result[:, :, 0])
print('배열 arr2:')
print(result[:, :, 1])


# 3차원 배열 dstack()
# 차원을 추가하지않고 단순히 병합
# 2개의 3차원 배열 (2*2*3) 생성
arr1 = np.array([
                 [[1,2,3],
                 [4,5,6]],

                 [[7, 8, 9],
                  [10, 11, 12]]
                 ])

arr2 = np.array([
                [[13,14,15],
                 [16,17,18]],

                [[19, 20, 21],
                 [22, 23, 24]]
])

print(arr1.shape)
print(arr2.shape)

result = np.dstack((arr1, arr2))
print(result)
print(result.shape)


# 배열 병합: concatenate()함수
a = np.array([[1, 2],
              [3, 4]])

b = np.array([[5, 6],
              [7, 8]])

# axis = 0(수직)
concat_0 = np.concatenate((a, b), axis=0)
print(concat_0)
print()

# axis = 1(수평)
concat_1 = np.concatenate((a, b), axis=1)
print(concat_1)
print()

# axis = None (1차원 배열로 평탄화)
concat_none = np.concatenate((a, b), axis=None)
print(concat_none)

# vsplit(): row-wise 분할
# np.vsplit(arr,n) 또는 np.split(arr, n, axis=0)
arr = np.arange(12).reshape(3, 4)
print(arr)

# 행 기준 분할
v_splits = np.vsplit(arr, 3) # 분할 개수
# v_splits = np.split(arr, 3, axis=0)

#
print(v_splits)
print(f'v_splits: {v_splits[0]}')
print(f'v_splits: {v_splits[1]}')
print(f'v_splits: {v_splits[2]}')

# 배열 분할(splitting): hsplit()
# hsplit(): column-wise 분할
h_splits = np.hsplit(arr, 2) # 수직 2등분
# h_splits = np.split(arr, 2, axis = 1)
print(h_splits[0])
print(h_splits[1])


# 특정 위치에서 배열 분할
# hsplit(array, [index1, index2]) 또는 hsplit(array, (index1, index2))
# (0~index1 - 1), (index1 ~index2 - 1) (index2 ~ 끝까지)
arr1 = np.arange(12).reshape(3, 4)
h_splits = np.hsplit(arr1, [1, 3])

print(h_splits[0])
print(h_splits[1])
print(h_splits[2])
print('-' * 20)

arr = [[1,2,3],
      [4,5,6],
      [7,8,9]]

df = arr.copy()
df[0][0] = 100
print(df)
print(arr)

#
arr = np.array([-2.5, -1.2, 0, 1.7, 3.4])

print(f'np.ceil(): {np.ceil(arr)}') # 가까운 정수로 올림
print(f'np.floor(): {np.floor(arr)}') # 내림
print(f'np.rint(): {np.rint(arr)}')  # 가장 가까운 정수로 반올림(부동소수점 형태)

print(f'np.round(): {np.round(arr, 0)}') # 지정된 자리수로 반올림 (정수 또는 부동 소수점)

print(f'np.abs(): {np.abs(arr)}')
print(f'np.sqrt(): {np.sqrt(arr)}')

# 삼각함수
angles = np.array([0, np.pi/4, np.pi/2, np.pi])
print(np.sin(angles))
print(np.cos(angles))

x = np.arange(1, 6)

# reduce(x)
y = np.add.reduce(x)
print(f'add.reduce: {y}')

y = np.multiply.reduce(x)
print(f'multiply.reduce: {y}')

# 계산 중 결과를 누적해서 저장
y = np.add.accumulate(x)
print(f'add.accumulate: {y}')

#
arr = np.array([1, 2, 3, 4, 5, 6])
indices = [0, 3]
result = np.add.reduceat(arr, indices)

result = np.multiply.reduceat(arr, [0, 2, 4])
print(result)

import numpy as np
arr = np.arange(1, 13).reshape(4, 3)
print('원본 배열:')
print(arr)

# 0 ~ 2행, 2 ~ 4행을 아래로 합침(indices=[0, 2])
result = np.add.reduceat(arr, [0, 2], axis=0)
print(result)

arr = np.arange(1, 13).reshape(4, 3)
print('원본 배열:')
print(arr)

# 각 행 별로 첫번째와 두번째 열, 나머지 열을 합산
result = np.add.reduceat(arr, [0, 2], axis=1)
print(result)


arr = np.arange(10).reshape(2, 5)
print(arr)

result = np.multiply.reduceat(arr, [0, 2, 4], axis=1)
print(result)
print('-' * 20)

arr = np.arange(1, 17).reshape(4, 4)
print(arr)

# 열 방향으로 구간합, 그 후 행 방향으로 또 reduceat 적용
result = np.add.reduceat(arr, [0, 2], axis=1)
print(result)
final = np.add.reduceat(result, [0, 2], axis=0)
print(final)

x = np.array([1, 9, 3, 4])
y = np.array([5, 6, 7, 8])

print(f'add(): {np.add(x, y)}')

# 인덱스별로 비교해서 큰 값/ 작은 값 반환
print(f'np.maximum(x, y): {np.maximum(x, y)}')
print(f'np.minimum(x, y): {np.minimum(x, y)}')

# 거듭제곱
print(f'np.power(x, 2): {np.power(x, 2)}')

# modf: 소수부와 정수부 분리
arr = np.array([3.14, -2.7, 5.8])
fractional, integer = np.modf(arr)
print(f'fractional: {fractional}')
print(f'integer: {integer}')


# 2차원 배열 시각화
# plt.imshow(arr, cmap=viridis): image show
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.family'] = 'Malgun Gothic'

# 2차원 배열 생성
arr = np.arange(16).reshape(4, 4)
plt.imshow(arr, cmap=cm.gray)
plt.title('2차원 배열 시각화 예제')
plt.xlabel('열')
plt.ylabel('행')
plt.show()


import numpy as np
import matplotlib.pyplot as plt

# seed(0)으로 고정, 난수로 8*8 배열(예 체스판 무늬 비슷하게) 생성
np.random.seed(0)
data = np.random.rand(8, 8)
print(data)

plt.imshow(data, cmap='hot')
plt.colorbar()
plt.title('8*8 난수 배열 히트맵')
plt.show()

###################################################
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

img = Image.open('never_giveup.jpg')
img.show()

# plt.imshow(img)
# plt.show()

######################################################
img_array = np.array(img) # PIL 이미지를 numpy 배열로 변환
print(img_array.shape)

# 1. RGB 채널 분리
r, g, b = img.array[:, :, 0], img.array[:, :, 1], img_array[:, :, 2]

gray_array = (0.2989 * r + 0.5870 * g + 0.1140 * b).astype(np.uint8)

gray_img = img.convert('L')
gray_img.show()

plt.imshow(gray_array, cmap='gray')
plt.axis('off') # 이거 off하면 그림만 보임 x축이랑 y축 없앨수 있음
plt.show()