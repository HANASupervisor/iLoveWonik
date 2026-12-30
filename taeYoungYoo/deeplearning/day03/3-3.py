import torch
import torch.nn as nn

from torch.utils.data import DataLoader
from torchvision import datasets
from torchvision.transforms import ToTensor

# 1. MNIST Dataset
train_dataset = datasets.MNIST(
    root='./data',
    train=True,
    transform=ToTensor()
)

# 2. Flatten
flatten = nn.Flatten()

# 3. Batch size 비교
for batch_size in [16, 32, 64, 128]:
    # DataLoader
    train_loader = DataLoader(
        dataset=train_dataset,
        batch_size=batch_size,
        shuffle=True
    )

    # 첫번째 Batch
    images, labels = next(iter(train_loader))

    # flatten
    flat_images = flatten(images)

    # shape 확인
    print(f"\n=== Batch Size = {batch_size} ===")
    print("Images  :", images.shape)
    print("Labels  :", labels.shape)
    print("Flatten :", flat_images.shape)