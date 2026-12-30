# Mini 실습 ④ — 하나의 Sample을 자세히 보자

import torch
import torch.nn as nn
import matplotlib.pyplot as plt

from torch.utils.data import DataLoader
from torchvision import datasets, transforms


# =====================================
# 1. Dataset
# =====================================

transform = transforms.ToTensor()

test_dataset = datasets.MNIST(
    root="./data",
    train=False,
    download=True,
    transform=transform
)


# =====================================
# 2. DataLoader
# =====================================

test_loader = DataLoader(
    test_dataset,
    batch_size=64,
    shuffle=False
)


# =====================================
# 3. Model
# =====================================

model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)


# =====================================
# 4. Batch 하나 가져오기
# =====================================

images, labels = next(
    iter(test_loader)
)


# =====================================
# 5. Sample 하나 선택
# =====================================

img = images[0]
label = labels[0]

print("Image Shape :", img.shape)
print("Target      :", label.item())


# =====================================
# 6. 이미지 확인
# =====================================

plt.imshow(
    img.squeeze(),
    cmap="gray"
)

plt.title(
    f"Target: {label.item()}"
)

plt.axis("off")
plt.show()


# =====================================
# 7. Batch 차원 추가
# =====================================

input_img = img.unsqueeze(0)

print(
    "Model Input Shape:",
    input_img.shape
)


# =====================================
# 8. Model Forward
# =====================================

model.eval()

with torch.no_grad():

    output = model(
        input_img
    )


print(
    "Output Shape:",
    output.shape
)

print(
    "\nOutput (Logits):"
)

print(output)


# =====================================
# 9. Softmax
# =====================================

probabilities = torch.softmax(
    output,
    dim=1
)

print(
    "\nProbabilities:"
)

print(probabilities)

print(
    "Probability Sum:",
    probabilities.sum().item()
)


# =====================================
# 10. Prediction
# =====================================

prediction = torch.argmax(
    output,
    dim=1
)


# =====================================
# 11. 가장 높은 확률
# =====================================

max_prob = probabilities.max()


# =====================================
# 12. 최종 결과
# =====================================

print(
    "\nPrediction:",
    prediction.item()
)

print(
    "Target:",
    label.item()
)

print(
    "Max Probability:",
    max_prob.item()
)

print(
    "Correct:",
    prediction.item()
    == label.item()
)