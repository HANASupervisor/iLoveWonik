import torch
import torch.nn as nn

model = nn.Sequential(
    # CNN Block 1
    nn.Conv2d(in_channels=1,
              out_channels=16,
              kernel_size=3,
              padding=1),
    nn.ReLU(),
    nn.MaxPool2d(kernel_size=2),

    # CNN Block 2
    nn.Conv2d(in_channels=16,
              out_channels=32,
              kernel_size=3,
              padding=1),
    nn.ReLU(),
    nn.MaxPool2d(kernel_size=2),

    # Classification
    nn.Flatten(),

    nn.Linear(128, 10)
)

print(model)
