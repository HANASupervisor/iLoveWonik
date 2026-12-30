from torchvision import datasets, transforms
from torch.utils.data import DataLoader
import torch.nn as nn

# 1. Dataset
transform = transforms.ToTensor()

train_dataset = datasets.MNIST(
    root="./data",
    train=True,
    download=True,
    transform=transform
)

# 2. DataLoader
train_loader = DataLoader(
    train_dataset, # 데이터셋 넣고
    batch_size=64, # 배치사이즈 설정해주고
    shuffle=True # 섞어주고
)

# 3. 첫 Batch
images, labels = next(iter(train_loader)) # train_loader에서 배치 하나만큼 꺼내서 images, labels에 할당

# 4. 원본 Shape
print("Before Flatten :", images.shape)

# 5. Flatten
# 방법 1.
# images_flat = images.view(images.size(0), -1)

# 방법 2. 
flatten = nn.Flatten()
images_flat = flatten(images)

# 6. Flatten 후 Shape
print("After Flatten  :", images_flat.shape)