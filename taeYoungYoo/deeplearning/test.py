# from pathlib import Path
# import random

# import matplotlib.pyplot as plt
# import numpy as np
# import torch
# import torch.nn as nn
# from torch.utils.data import DataLoader
# from torchvision import datasets, transforms

# SEED = 42
# BATCH_SIZE = 64
# EPOCHS = 5
# LEARNING_RATE= 0.001
# DATA_DIR = Path('data')
# OUTPUT_DIR = Path('outputs')
# MODEL_PATH = OUTPUT_DIR / 'cifar10_cnn.pt'

# CLASS_NAMES = (
#     'airplane', 'automobile', 'bird', 'cat', 'deer',
#     'dog', 'frog', 'horse', 'ship', 'truck',
# )

# def set_seed(seed: int = SEED) -> None:
#     random.seed(seed)
#     np.random.seed(seed)
#     torch.manual_seed(seed)
#     if torch.cuda.is_available():
#         torch.cuda.manual_seed_all(seed)


# def select_device() -> torch.device:
#     if torch.cuda.is_available():
#         return torch.device('cuda')
#     elif torch.backends.mps.is_available():
#         return torch.device('mps')
#     return torch.device('cpu')


# def build_loaders(batch_size: int = BATCH_SIZE):
#     # CIFAR-10 channel mean/std values commonly used for normalization
#     transform = transforms.Compose([
#         transforms.ToTensor(),
#         transforms.Normalize(
#             mean=(0.4914, 0.4822, 0.4465),
#             std=(0.2470, 0.2435, 0.2616),
#         ),
#     ])

#     train_dataset = datasets.CIFAR10(
#         root=DATA_DIR, train=True, download=True, transform=transform
#     )
#     test_dataset = datasets.CIFAR10(
#         root=DATA_DIR, train=False, download=True, transform=transform
#     )
#     train_loader = DataLoader(
#         train_dataset, batch_size=batch_size, shuffle=True, num_workers=0
#     )
#     test_loader = DataLoader(
#         test_dataset, batch_size=batch_size, shuffle=False, num_workers=0
#     )
#     return train_loader, test_loader


# class ColorCNN(nn.Module):
#     def __init__(self):
#         super().__init__()
#         self.features = nn.Sequential(
#             nn.Conv2d(3, 32, kernel_size=3, padding=1),
#             nn.ReLU(),
#             nn.MaxPool2d(2),
#             nn.Conv2d(32, 64, kernel_size=3, padding=1),
#             nn.ReLU(),
#             nn.MaxPool2d(2),
#         )

#         self.classifier = nn.Sequential(
#             nn.Flatten(),
#             nn.Linear(64 * 8 * 8, 128),
#             nn.ReLU(),
#             nn.Linear(128, 10),
#         )

#     def forward(self, x: torch.Tensor) -> torch.Tensor:
#         x = self.features(x)
#         return self.classifier(x)


# def inspect_shapes(model: ColorCNN, device: torch.device) -> None:
#     x = torch.randn(4, 3, 32, 32, device=device)
#     print("Input : ", tuple(x.shape))
#     for name, layer in model.features.named_children():
#         x = layer(x)
#         print(f"features[{name}]: {tuple(x.shape)}")
#     for name, layer in model.classifier.named_children():
#         x = layer(x)
#         print(f"classifier[{name}]: {tuple(x.shape)}")


# def train_one_epoch(model, loader, criterion, optimizer, device):
#     # 모델 학습 과정
#     model.train()
#     running_loss = 0.0
#     correct = 0
#     total = 0

#     for images, labels in loader:
#         images, labels = images.to(device), labels.to(device)
#         # 옵티마이저 초기화
#         optimizer.zero_grad()
#         # 순전파
#         outputs = model(images)
#         # loss 계산
#         loss = criterion(outputs, labels)
#         # gradient 계산
#         loss.backward()
#         # 옵티마이저 업데이트
#         optimizer.step()

#         running_loss += loss.item() * images.size(0)
#         predictions = outputs.argmax(dim=1)
#         correct += (predictions == labels).sum().item()
#         total += labels.size(0)

#     return running_loss / total, 100 * correct / total


import torch
import cv2
import matplotlib.pyplot as plt

image = cv2.imread('yoo.png')
# cv2.imshow('yoo.png', image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
print(image.shape)

# image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR) # RGB -> BGR
# print(image.shape)

# numpy 배열 -> Pytorch Tensor
image_tensor = torch.from_numpy(image)
print(image_tensor.shape)
print(image_tensor.size(0))

# 차원 숫자 변경
image_tensor = image_tensor.permute(2, 0, 1)
print(image_tensor.shape)

# 배치 차원 추가
image_tensor = image_tensor.unsqueeze(0) # (배치, 채널, 높이, 너비)
print(image_tensor.shape)

# # 모델 입력용 실수 변환 + 픽셀 값을 0~1로 변환
# image_tensor = image_tensor.float()/ 255.0

