# MNIST Dataset과 Shape 확인하기
from torchvision import datasets
from torchvision.transforms import ToTensor
from torch.utils.data import DataLoader
import matplotlib.pyplot as plt
import torch.nn as nn

# 1. MMIST Dataset 생성
train_dataset = datasets.MNIST(
    root='./data',
    train=True,
    download=True,
    transform=ToTensor()
)

# 2. Dataset 크기 확인
print("Dataset Size:", len(train_dataset))


# 3. Sample 하나 확인
image, label = train_dataset[0]

print("Image Shape:", image.shape)
print("Label:", label)


# 4. 여러 Sample 확인
print("\n--- Samples ---")

for i in range(5):
    image, label = train_dataset[i]
    print(
        f"[{i}] "
        f"image.shape={image.shape}, "
        f"label={label}"
    )


# 5. 실제 Image 확인
image, label = train_dataset[0]

print('이미지 shape:', image.shape)

plt.imshow(
    image.squeeze(),
    cmap="gray"
)

plt.title(f"Label: {label}")
plt.axis("off")
plt.show()


# 6. DataLoader 생성
train_loader = DataLoader(
    train_dataset,
    batch_size=64,
    shuffle=True
)


# 7. Batch 하나 가져오기
images, labels = next(iter(train_loader))


# 8. Batch Shape 확인
print("\n--- Batch ---")
print("Images Shape:", images.shape)
print("Labels Shape:", labels.shape)

flatten = nn.Flatten()

flat_image = flatten(images)

print(images.shape)
print(flat_image.shape)

# 첫번째 sample확인
print(images[0].shape)
print(flat_image[0].shape)

print(images.numel())
print(flat_image.numel())
