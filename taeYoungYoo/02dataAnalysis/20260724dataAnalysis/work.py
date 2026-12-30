# 1. 이미지 처리 (hw5.ipynb)
# n Lenna 이미지를 읽어서 numpy의 배열로 저장 및 화면 출력
# ü Pillow 라이브러리의 Image.open(‘파일명’)
# ü plt.imshow(image_array): 행렬 데이터 시각화
from PIL import Image
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import numpy as np
import copy

image = Image.open('Lenna.png')
image_copy1 = copy.deepcopy(image)

image_array = np.array(image_copy1)
print(image_array.shape)

plt.imshow(image)
plt.axis('off')
plt.show()

#image_array 배열에서 원본, Red, Green, Blue 채널의 데이터만 읽어서 각 데이터를
# subplot 그래프로 출력
# ü Red 채널 데이터 읽기: image_array[:,:, 0]
# ü 총 4개의 subplot 그리기(원본, Red, Green, Blue channel)
image_array = np.array(image_copy1)
r, g, b = image_array[:, :, 0], image_array[:, :, 1], image_array[:, :, 2]
plt.subplot(2, 2, 1)
plt.imshow(image_array)
plt.subplot(2, 2, 2)
plt.imshow(r)
plt.subplot(2, 2, 3)
plt.imshow(g)
plt.subplot(2, 2, 4)
plt.imshow(b)
plt.axis('off')
plt.show()

print(r, g, b)

# 이미지 데이터를 깊은 복사 수행 후 RGB 색상 중 Red, Green, Blue 데이터만 화면에
# 출력
# ü Red 채널 데이터 읽기: Green, Blue 채널의 값을 0으로 설정
# ü 단순히 하나의 채널 데이터만 가져오면 녹색 형태의 이미지 출력됨
image_copy2 = copy.deepcopy(image)
image_array2 = np.array(image_copy2)
print(image_array2.shape)
plt.subplot(2, 2, 1)
plt.imshow(image_array)
# r, g, b를 전부 r에 칼라맵으로 넣고 그걸로 풀어보자
r, g, b = image_array2[:, :, 0], image_array2[:, :, 1] * 0, image_array2[:, :, 2] *0
dup_img = np.dstack((r, g, b))
plt.subplot(2, 2, 2)
plt.imshow(dup_img)
# green은 채널값 0 넣기
r1, g1, b1 = image_array2[:, :, 0] * 0, image_array2[:, :, 1], image_array2[:, :, 2] * 0
dup_img2 = np.dstack((r1, g1, b1))
plt.subplot(2, 2, 3)
plt.imshow(dup_img2)
# blue
r1, g1, b1 = image_array2[:, :, 0] * 0, image_array2[:, :, 1] * 0, image_array2[:, :, 2]
dup_img3 = np.dstack((r1, g1, b1))
plt.subplot(2, 2, 4)
plt.imshow(dup_img3)
plt.axis('off')
plt.show()

# 반전 이미지 출력
# ü 255 – 원본 배열의 값: Broadcasting 활용
# ü plt.axis(‘off’): 눈금 제거

image_copy3 = copy.deepcopy(image)
image_array3 = np.array(image_copy3)

r, g, b = 255 - image_array3[:, :, 0], 255 - image_array3[:, :, 1], 255 - image_array3[:, :, 2]
dup_img4 = np.dstack((r, g, b))
plt.imshow(dup_img4)
plt.axis('off')
plt.show()


# 밝기 증가 및 감소 후 2개의 이미지 출력
#
# 4
#
# ü 밝기 증가: 배열의 값에 1.5배 증가
# ü 밝기 감소: 배열의 값에 0.7배 감소
# ü RGB값이 255를 증가하거나, 0보다 작은 경우 np.clip(array, 최소값, 최대값)
# 함수 사용
# ü bright_img = np.clip((image_array * 1.5), 0, 255).astype(int)

bright_img = np.clip((image_array * 1.5), 0, 255).astype(int)
dark_img = np.clip((image_array * 0.7), 0, 255).astype(int)

plt.subplot(1, 2, 1)
plt.imshow(bright_img)
plt.subplot(1, 2, 2)
plt.imshow(dark_img)
plt.axis('off')
plt.show()


# n 이미지 좌우 반전 및 상하 반전
# ü 좌우(left/right) 반전: np.fliplr(array)
# ü 상하(up/down) 반전: np.flipud(array)
flip_left_right = np.fliplr(image_array)
flip_up_down = np.flipud(image_array)

plt.subplot(1, 2, 1)
plt.title('Flip left/right')
plt.imshow(flip_left_right)
plt.axis('off')
plt.subplot(1, 2, 2)
plt.title('Flip Up/down')
plt.imshow(flip_up_down)
plt.axis('off')
plt.show()


# 2차원 배열을 1차원 배열로 변환 후 히스토그램 작성
# ü array.flatten() 또는 array.ravel() 사용
image_copy5 = copy.deepcopy(image)
image_arra5 = np.array(image_copy5)
r, g, b = image_arra5[:, :, 0], image_arra5[:, :, 1], image_arra5[:, :, 2]
dup_img5 = np.dstack((r, g, b))
dup_img5 = np.array(dup_img5)
for_hist = dup_img5.flatten()
plt.hist(for_hist,bins=255)
plt.show()