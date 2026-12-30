import torch
import torch.nn as nn

from torchvision import datasets
from torchvision.transforms import ToTensor
from torch.utils.data import DataLoader

# 1. MNIST Dataset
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


# 3. DNN Classification Model
model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)


# 4. 첫 번째 Batch 가져오기
images, labels = next(iter(train_loader))


# 5. Input 확인
print("=== Input ===")
print("Images Shape :", images.shape)
print("Labels Shape :", labels.shape)
print("Labels       :", labels[:10])


# 6. Forward
outputs = model(images)


# 7. Output 확인
print("\n=== Output ===")
print("Outputs Shape:", outputs.shape)


# 8. 첫 번째 Sample 확인
print("\n=== First Sample ===")
print("Label :", labels[0])
print("Output:", outputs[0])


