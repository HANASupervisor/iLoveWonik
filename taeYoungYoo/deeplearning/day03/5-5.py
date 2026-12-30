import torch
import torch.nn as nn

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
# 4. Batch
# =====================================

images, labels = next(
    iter(test_loader)
)


# =====================================
# 5. Forward
# =====================================

model.eval()

with torch.no_grad():

    outputs = model(
        images
    )


print(
    "Outputs Shape:",
    outputs.shape
)


# =====================================
# 6. 첫 Sample
# =====================================

scores = outputs[0]

print(
    "\nScores:"
)

print(scores)


# =====================================
# 7. max()
# =====================================

max_score = scores.max()

print(
    "\nMax Score:",
    max_score.item()
)


# =====================================
# 8. argmax()
# =====================================

max_index = scores.argmax()

print(
    "Max Index:",
    max_index.item()
)


# =====================================
# 9. Prediction / Target
# =====================================

prediction = max_index.item()
target = labels[0].item()

print(
    "\nPrediction:",
    prediction
)

print(
    "Target:",
    target
)


# =====================================
# 10. torch.max()
# =====================================

value, index = torch.max(
    scores,
    dim=0
)

print(
    "\ntorch.max Value:",
    value.item()
)

print(
    "torch.max Index:",
    index.item()
)


# =====================================
# 11. Batch 전체 Prediction
# =====================================

predictions = outputs.argmax(
    dim=1
)

print(
    "\nPredictions Shape:",
    predictions.shape
)

print(
    "First 10 Predictions:",
    predictions[:10]
)

print(
    "First 10 Targets:",
    labels[:10]
)