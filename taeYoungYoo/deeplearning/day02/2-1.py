# 실제 Image를 확인해 보자

from torchvision import datasets
from torchvision.transforms import ToTensor
import matplotlib.pyplot as plt


# 1. MNIST Dataset 생성
train_dataset = datasets.MNIST(
    root="./data",
    train=True,
    download=True,
    transform=ToTensor()
)


# 2. 확인할 Sample 선택
index = 0


# 3. Sample 가져오기
image, label = train_dataset[index]


# 4. Tensor 정보 확인
print("Sample Index :", index)
print("Image Shape  :", image.shape)
print("Label        :", label)


# 5. squeeze 전후 Shape 확인
print("Before squeeze:", image.shape)
print("After squeeze :", image.squeeze().shape)


# 6. 실제 Image 표시
plt.imshow(
    image.squeeze(),
    cmap="gray"
)

plt.title(f"Label: {label}")
plt.axis("off")
plt.show()