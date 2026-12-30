# Mini 실습
import torch
import torch.nn as nn

from torch.utils.data import DataLoader
from torchvision import datasets, transforms

# Dataset
transforms = transforms.ToTensor()

test_dataset = datasets.MNIST(
    root='./data',
    train=False,
    download=False,
    transform=transforms
)

# 2. DataLoader
test_loader = DataLoader(
    test_dataset,
    batch_size=64,
    shuffle=False
)

# 3. Model
model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)


# 4. Batch 하나 가져오기
images, labels = next(
    iter(test_loader)
)


# 5. Forward
outputs = model(images)


# 6. Shape 확인
print(
    "Images Shape:",
    images.shape
)

print(
    "Labels Shape:",
    labels.shape
)

print(
    "Outputs Shape:",
    outputs.shape
)


# 7. 첫 Sample 확인
print(
    "\nFirst Sample Output:"
)

print(outputs[0])

print(
    "First Output Shape:",
    outputs[0].shape
)

print(
    "Target:",
    labels[0].item()
)
