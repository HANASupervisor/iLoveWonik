import random
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

from model import FashionCNN
import json


def set_seed(seed=42):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def get_device():
    if torch.backends.mps.is_available():
        return torch.device('mps')
    elif torch.cuda.is_available():
        return torch.device('cuda')
    return torch.device('cpu')

# cpu, cuda 설정
set_seed(42)
device = get_device()
transforms = transforms.ToTensor()

# 데이터 불러오기
train_dataset = datasets.FashionMNIST(
    root='data', train=True, download=True, transform=transforms
)

test_dataset = datasets.FashionMNIST(
    root='data', train=False, download=True, transform=transforms
)

# batch size
batch_size = 64
train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
test_loader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False)

images, labels = next(iter(train_loader))
print("Device:", device)
print("Train/Test:", len(train_dataset), len(test_dataset))
print("Image batch:", images.shape)
print("Label batch:", labels.shape)

model = FashionCNN().to(device)
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

with torch.no_grad():
    test_output = model(images[:4].to(device))
print('Forward output:', test_output.shape)


epochs = 5
loss_history = []

for epoch in range(epochs):
    model.train()
    running_loss = 0.0
    sample_count = 0

    for images, labels in train_loader:
        images = images.to(device)
        labels = labels.to(device)

        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()

        current_batch_size = images.size(0)
        running_loss += loss.item() * current_batch_size
        sample_count += current_batch_size

    epoch_loss = running_loss / sample_count
    loss_history.append(epoch_loss)
    print(f"Epoch {epoch + 1}/{epochs}, Loss: {epoch_loss:.4f}")

output_dir = Path("outputs")
output_dir.mkdir(parents=True, exist_ok=True)

plt.figure(figsize=(7, 4.5))
plt.plot(range(1, epochs + 1), loss_history, marker="o")
plt.title("FashionMNIST CNN Training Loss")
plt.xlabel("Epoch")
plt.ylabel("Average Training Loss")
plt.xticks(range(1, epochs + 1))
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(output_dir / "loss_curve.png", dpi=160)
plt.close()

model.eval()
correct = 0
total = 0
prediction_examples = []

with torch.no_grad():
    for images, labels in test_loader:
        images = images.to(device)
        labels = labels.to(device)

        outputs = model(images)
        predictions = outputs.argmax(dim=1)

        correct += (predictions == labels).sum().item()
        total += labels.size(0)

        for image, actual, predicted in zip(
            images.cpu(), labels.cpu(), predictions.cpu()
        ):
            prediction_examples.append(
                (image, int(actual), int(predicted))
            )

test_accuracy = 100.0 * correct / total
print(f"Test Accuracy: {test_accuracy:.2f}%")


class_names = [
    "T-shirt/top", "Trouser", "Pullover", "Dress", "Coat",
    "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"
]


def save_prediction(example, filename, title):
    image, actual, predicted = example
    plt.figure(figsize=(4.8, 4.8))
    plt.imshow(image.squeeze(0), cmap="gray")
    plt.title(
        f"{title}\nActual: {class_names[actual]}\n"
        f"Prediction: {class_names[predicted]}"
    )
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(output_dir / filename, dpi=160)
    plt.close()


correct_example = next(
    item for item in prediction_examples if item[1] == item[2]
)
wrong_example = next(
    item for item in prediction_examples if item[1] != item[2]
)

save_prediction(correct_example, "prediction_correct.png", "Correct Prediction")
save_prediction(wrong_example, "prediction_wrong.png", "Wrong Prediction")

checkpoint_path = output_dir / "fashion_cnn.pth"
torch.save(model.state_dict(), checkpoint_path)

model.eval()
sample_images, _ = next(iter(test_loader))
sample_images = sample_images[:8].to(device)

with torch.no_grad():
    prediction_before = model(sample_images).argmax(dim=1).cpu()

loaded_model = FashionCNN().to(device)
state_dict = torch.load(
    checkpoint_path,
    map_location=device,
    weights_only=True
)
loaded_model.load_state_dict(state_dict)
loaded_model.eval()

with torch.no_grad():
    prediction_after = loaded_model(sample_images).argmax(dim=1).cpu()

save_load_match = torch.equal(prediction_before, prediction_after)
print("Save/Load Prediction Match:", save_load_match)


metrics = {
    "batch_size": batch_size,
    "epochs": epochs,
    "learning_rate": 0.001,
    "optimizer": "Adam",
    "loss_function": "CrossEntropyLoss",
    "final_training_loss": round(loss_history[-1], 6),
    "test_accuracy_percent": round(test_accuracy, 4),
    "save_load_prediction_match": save_load_match,
}

with open(output_dir / "metrics.json", "w", encoding="utf-8") as file:
    json.dump(metrics, file, ensure_ascii=False, indent=2)

