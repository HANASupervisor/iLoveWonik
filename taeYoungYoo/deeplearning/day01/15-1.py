import torch
import torch.nn as nn

# model 정의
class SimpleModel(nn.Module):
    def __init__(self):
        super().__init__()

        # Hidden Layer
        self.fc1 = nn.Linear(1, 4)

        # Activation Function
        self.relu = nn.ReLU()

        # Output Layer
        self.fc2 = nn.Linear(4, 1)

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)

        return x

# Model 생성
model = SimpleModel()

# Model 구조 확인
print('==== Model ====')
print(model)

# Input tensor
x = torch.tensor([
    [1.0],
    [2.0],
    [3.0]
])

# Forward
prediction = model(x)

# 결과 확인
print('==== input ====')
print(x)

print('==== Prediction ====')
print(prediction)

# shape 확인
print('==== shape ====')
print('Input Shape:', x.shape)
print('Output Shape:', prediction.shape)

# Parameter 확인
print('==== Parameter ====')
for name, parameter in model.named_parameters():
    print(name, parameter.shape)



############# 15-2 ########################
import torch
import torch.nn as nn


# ----------------------------------------
# 1. Model 정의
# ----------------------------------------
class SimpleModel(nn.Module):

    def __init__(self):
        super().__init__()

        self.fc1 = nn.Linear(1, 4)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(4, 1)

    def forward(self, x):

        print("Input      :", x.shape)

        x = self.fc1(x)
        print("After fc1  :", x.shape)

        x = self.relu(x)
        print("After ReLU :", x.shape)

        x = self.fc2(x)
        print("After fc2  :", x.shape)

        return x


# ----------------------------------------
# 2. Model 생성
# ----------------------------------------
model = SimpleModel()


# ----------------------------------------
# 3. Model 구조 확인
# ----------------------------------------
print("=== Model Structure ===")
print(model)


# ----------------------------------------
# 4. Input Tensor
# ----------------------------------------
x = torch.tensor([
    [1.0],
    [2.0],
    [3.0]
])


# ----------------------------------------
# 5. Forward 실행
# ----------------------------------------
print("\n=== Forward ===")

output = model(x)


# ----------------------------------------
# 6. 최종 결과 확인
# ----------------------------------------
print("\n=== Result ===")

print("Input:")
print(x)

print("\nOutput:")
print(output)

print("\nInput Shape :", x.shape)
print("Output Shape:", output.shape)

