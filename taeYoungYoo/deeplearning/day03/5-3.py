# Mini 실습 ③ — Prediction 구하기

import torch
import torch.nn as nn

from torch.utils.data import DataLoader
from torchvision import datasets, transforms


# ==================================
# 1. Dataset
# ==================================

transform = transforms.ToTensor()

test_dataset = datasets.MNIST(
    root="./data",
    train=False,
    download=True,
    transform=transform
)


# ==================================
# 2. DataLoader
# ==================================

test_loader = DataLoader(
    test_dataset,
    batch_size=64,
    shuffle=False
)


# ==================================
# 3. Model
# ==================================

model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)


# ==================================
# 4. Batch 하나 가져오기
# ==================================

images, labels = next(
    iter(test_loader)
)


# ==================================
# 5. Forward
# ==================================

outputs = model(images)


print(
    "Outputs Shape:",
    outputs.shape
)


# ==================================
# 6. Prediction
# ==================================

predictions = outputs.argmax(
    dim=1
)


print(
    "Prediction Shape:",
    predictions.shape
)


# ==================================
# 7. 결과 확인
# ==================================

print(
    "\nPredictions:",
    predictions[:10]
)

print(
    "Targets:",
    labels[:10]
)


# ==================================
# 8. 정답 여부
# ==================================

correct = (
    predictions == labels
)

print(
    "Correct:",
    correct[:10]
)


# ==================================
# 9. 첫 Sample 자세히 확인
# ==================================

print(
    "\nFirst Output:",
    outputs[0]
)

print(
    "Max Score:",
    outputs[0].max().item()
)

print(
    "Prediction:",
    predictions[0].item()
)

print(
    "Target:",
    labels[0].item()
)