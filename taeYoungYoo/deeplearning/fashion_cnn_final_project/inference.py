import torch
from torchvision import datasets, transforms

from model import FashionCNN

device = torch.device(
    "cuda" if torch.cuda.is_available()
    else "mps" if torch.backends.mps.is_available()
    else "cpu"
)

model = FashionCNN().to(device)
state_dict = torch.load(
    "outputs/fashion_cnn.pth",
    map_location=device,
    weights_only=True
)
model.load_state_dict(state_dict)
model.eval()

test_dataset = datasets.FashionMNIST(
    root="data", train=False, download=True,
    transform=transforms.ToTensor()
)
image, actual_label = test_dataset[0]
input_batch = image.unsqueeze(0).to(device)

with torch.no_grad():
    outputs = model(input_batch)
    probabilities = torch.softmax(outputs, dim=1)
    predicted_label = probabilities.argmax(dim=1).item()

print("Input shape:", input_batch.shape)    # [1, 1, 28, 28]
print("Output shape:", outputs.shape)       # [1, 10]
print("Actual:", actual_label)
print("Prediction:", predicted_label)

