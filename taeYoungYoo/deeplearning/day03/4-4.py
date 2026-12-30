#  Mini 실습 ② — Hidden Layer 크기 바꾸기

import torch
import torch.nn as nn

from torchvision import datasets
from torchvision.transforms import ToTensor
from torch.utils.data import DataLoader


# 1. Dataset
train_dataset = datasets.MNIST(
    root="./data",
    train=True,
    download=True,
    transform=ToTensor()
)


# 2. DataLoader
train_loader = DataLoader(
    train_dataset,
    batch_size=64,
    shuffle=True
)


# 3. Batch 하나 가져오기
images, labels = next(iter(train_loader))


# 4. Hidden = 64
model_64 = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 64),
    nn.ReLU(),
    nn.Linear(64, 10)
)


# 5. Hidden = 128
model_128 = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)


# 6. Hidden = 256
model_256 = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 256),
    nn.ReLU(),
    nn.Linear(256, 10)
)


# 7. Forward
output_64 = model_64(images)
output_128 = model_128(images)
output_256 = model_256(images)


# 8. Output Shape 비교
print("=== Output Shape ===")
print("Hidden  64 :", output_64.shape)
print("Hidden 128 :", output_128.shape)
print("Hidden 256 :", output_256.shape)


# 9. Parameter 수 비교
def count_parameters(model):
    return sum(p.numel() for p in model.parameters())


print("\n=== Parameter Count ===")
print("Hidden  64 :", count_parameters(model_64))
print("Hidden 128 :", count_parameters(model_128))
print("Hidden 256 :", count_parameters(model_256))
