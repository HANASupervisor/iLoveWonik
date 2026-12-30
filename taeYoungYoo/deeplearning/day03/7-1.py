# Mini 실습 ① — Test Dataset과 DataLoader 만들기
import torch

from torchvision import datasets
from torchvision.transforms import ToTensor

from torch.utils.data import DataLoader


# 1. Test Dataset
test_dataset = datasets.MNIST(
    root="./data",
    train=False,
    download=True,
    transform=ToTensor()
)


# 2. Dataset 크기 확인
print(
    "Test Dataset Size:",
    len(test_dataset)
)


# 3. 첫 Sample 확인
image, label = test_dataset[0]

print(
    "Single Image Shape:",
    image.shape
)

print(
    "Single Label:",
    label
)


# 4. Test DataLoader
test_loader = DataLoader(
    test_dataset,
    batch_size=64,
    shuffle=False
)


# 5. Batch 개수 확인
print(
    "Test DataLoader Batch Count:",
    len(test_loader)
)


# 6. 첫 번째 Batch
images, labels = next(
    iter(test_loader)
)


# 7. Shape 확인
print(
    "Batch Images Shape:",
    images.shape
)

print(
    "Batch Labels Shape:",
    labels.shape
)


# 8. 처음 10개 Label
print(
    "First 10 Labels:",
    labels[:10]
)