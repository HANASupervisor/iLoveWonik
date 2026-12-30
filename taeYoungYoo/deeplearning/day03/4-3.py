# Mini 실습 — 첫 Sample의 Output 확인

import torch
import torch.nn as nn
import matplotlib.pyplot as plt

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


# 3. DNN Model
model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)


# 4. Batch 하나 가져오기
images, labels = next(iter(train_loader))


# 5. Forward
outputs = model(images)

print("Outputs Shape:", outputs.shape)


# 6. 첫 번째 Sample
first_output = outputs[0]

print("\n=== First Sample ===")
print("Image Shape :", images[0].shape)
print("Target      :", labels[0].item())
print("Output Shape:", first_output.shape)
print("Output      :", first_output)


# 7. 가장 큰 Score
max_score = first_output.max()

print("\nMax Score:", max_score.item())


# 8. Prediction
prediction = first_output.argmax()

print("Prediction:", prediction.item())


# 9. Target과 Prediction 비교
print("\n=== Result ===")
print("Target     :", labels[0].item())
print("Prediction :", prediction.item())


# 10. Image 확인
plt.imshow(images[0].squeeze(), cmap="gray")
plt.title(
    f"Target: {labels[0].item()} / "
    f"Prediction: {prediction.item()}"
)
plt.axis("off")
plt.show()