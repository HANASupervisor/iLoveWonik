import torch
import torch.nn as nn

images = torch.randn(64, 1, 28, 28)
print(images.shape)


wrong_model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(64, 10)
)

print(wrong_model)


# forward
try:
    outputs = wrong_model(images)
except RuntimeError as e:
    print('error')
    print(e)


correct_model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)

print("\n=== Correct Model ===")
print(correct_model)


outputs = correct_model(images)

print('Result')
print('Input Shape:', images.shape)
print('Output Shape:', outputs.shape)