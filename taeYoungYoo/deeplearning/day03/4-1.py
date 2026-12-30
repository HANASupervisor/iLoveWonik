import torch
import torch.nn as nn

torch.manual_seed(42)
# model
model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)

# 2. Model 구조 확인
print(model)


# 3. MNIST와 같은 Shape의 Dummy Batch
x = torch.randn(64, 1, 28, 28)

# 
print("Input Shape:", x.shape)

# forward
outputs = model(x)


# output 확인
print(outputs.shape)

# 첫 번째 Sample의 Output
print(outputs[0])