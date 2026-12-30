import torch 
import torch.nn as nn

###################### 8 - 1 ########################
# 1. Model 정의
class SimpleModel(nn.Module):
    def __init__(self):
        super().__init__()

        self.fc1 = nn.Linear(3, 4)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(4, 2)

    def forward(self, x):

        # Input 확인
        print("① Input")
        print(x)
        print("Shape :", x.shape)

        # 첫 번째 Linear
        x = self.fc1(x)

        print("\n② fc1 결과")
        print(x)
        print("Shape :", x.shape)

        # ReLU
        x = self.relu(x)

        print("\n③ ReLU 결과")
        print(x)
        print("Shape :", x.shape)

        # 두 번째 Linear
        x = self.fc2(x)

        print("\n④ fc2 결과")
        print(x)
        print("Shape :", x.shape)

        return x


# 2. Model 생성
model = SimpleModel()

# 3. Input 생성
x = torch.tensor([
    [1.0, 2.0, 3.0]
])

# 4. Forward 실행
output = model(x)

# 최종 output 확인
print('Final Output')
print(output)
print('shape:', output.shape)



################### 8 - 2 ######################
# seed 고정 #
torch.manual_seed(42)

# hidden size를 변경할 수 있는 Model 정의
class MyModel(nn.Module):
    def __init__(self, hidden_size):
        super().__init__()

        # Input Feature = 3
        # Hidden_Feature = hidden_size
        self.fc1 = nn.Linear(3, hidden_size)

        # Activation Function
        self.relu = nn.ReLU()

        # Hidden Feature = hidden_size
        # Output Feature = 2
        self.fc2 = nn.Lienar(hidden_size, 2)

    def forward(self, x):

        print("Input :", x.shape)

        # 첫 번째 Linear
        x = self.fc1(x)
        print("fc1   :", x.shape)

        # ReLU
        x = self.relu(x)
        print("ReLU  :", x.shape)

        # 두 번째 Linear
        x = self.fc2(x)
        print("fc2   :", x.shape)

        return x


# --------------------------------------------------
# 2. Input Tensor 생성
# --------------------------------------------------
x = torch.tensor([
    [1.0, 2.0, 3.0]
])

print("Input Tensor")
print(x)
print("Input Shape :", x.shape)


# --------------------------------------------------
# 3. Hidden Size = 4
# --------------------------------------------------
print("\n" + "=" * 60)
print("Model A : Hidden Size = 4")
print("=" * 60)

model_a = MyModel(hidden_size=4)

print("\n[Model Structure]")
print(model_a)

print("\n[Forward]")
output_a = model_a(x)

print("\n[Output]")
print(output_a)
print("Output Shape :", output_a.shape)


# --------------------------------------------------
# 4. Model A Parameter 확인
# --------------------------------------------------
print("\n[Parameter Shape]")

for name, param in model_a.named_parameters():
    print(
        f"{name:12s}",
        "Shape =", list(param.shape),
        "Count =", param.numel()
    )


# --------------------------------------------------
# 5. Model A 전체 Parameter 개수
# --------------------------------------------------
params_a = sum(
    p.numel()
    for p in model_a.parameters()
)

print("\nTotal Parameters :", params_a)


# --------------------------------------------------
# 6. Hidden Size = 6
# --------------------------------------------------
print("\n" + "=" * 60)
print("Model B : Hidden Size = 6")
print("=" * 60)

model_b = MyModel(hidden_size=6)

print("\n[Model Structure]")
print(model_b)

print("\n[Forward]")
output_b = model_b(x)

print("\n[Output]")
print(output_b)
print("Output Shape :", output_b.shape)


# --------------------------------------------------
# 7. Model B Parameter 확인
# --------------------------------------------------
print("\n[Parameter Shape]")

for name, param in model_b.named_parameters():
    print(
        f"{name:12s}",
        "Shape =", list(param.shape),
        "Count =", param.numel()
    )


# --------------------------------------------------
# 8. Model B 전체 Parameter 개수
# --------------------------------------------------
params_b = sum(
    p.numel()
    for p in model_b.parameters()
)

print("\nTotal Parameters :", params_b)


# --------------------------------------------------
# 9. Hidden Size = 8
# --------------------------------------------------
print("\n" + "=" * 60)
print("Model C : Hidden Size = 8")
print("=" * 60)

model_c = MyModel(hidden_size=8)

print("\n[Model Structure]")
print(model_c)

print("\n[Forward]")
output_c = model_c(x)

print("\n[Output]")
print(output_c)
print("Output Shape :", output_c.shape)


# --------------------------------------------------
# 10. Model C Parameter 확인
# --------------------------------------------------
print("\n[Parameter Shape]")

for name, param in model_c.named_parameters():
    print(
        f"{name:12s}",
        "Shape =", list(param.shape),
        "Count =", param.numel()
    )


# --------------------------------------------------
# 11. Model C 전체 Parameter 개수
# --------------------------------------------------
params_c = sum(
    p.numel()
    for p in model_c.parameters()
)

print("\nTotal Parameters :", params_c)


# --------------------------------------------------
# 12. 전체 결과 비교
# --------------------------------------------------
print("\n" + "=" * 60)
print("Hidden Size 비교")
print("=" * 60)

print("Hidden = 4")
print("Output Shape :", output_a.shape)
print("Parameters   :", params_a)

print("\nHidden = 6")
print("Output Shape :", output_b.shape)
print("Parameters   :", params_b)

print("\nHidden = 8")
print("Output Shape :", output_c.shape)
print("Parameters   :", params_c)


# --------------------------------------------------
# 13. Parameter Shape 비교
# --------------------------------------------------
print("\n" + "=" * 60)
print("Parameter Shape 비교")
print("=" * 60)

print("\nHidden = 4")
print("fc1.weight :", model_a.fc1.weight.shape)
print("fc1.bias   :", model_a.fc1.bias.shape)
print("fc2.weight :", model_a.fc2.weight.shape)
print("fc2.bias   :", model_a.fc2.bias.shape)

print("\nHidden = 6")
print("fc1.weight :", model_b.fc1.weight.shape)
print("fc1.bias   :", model_b.fc1.bias.shape)
print("fc2.weight :", model_b.fc2.weight.shape)
print("fc2.bias   :", model_b.fc2.bias.shape)

print("\nHidden = 8")
print("fc1.weight :", model_c.fc1.weight.shape)
print("fc1.bias   :", model_c.fc1.bias.shape)
print("fc2.weight :", model_c.fc2.weight.shape)
print("fc2.bias   :", model_c.fc2.bias.shape)






################ 8 - 3 ############################
torch.manual_seed(42)


class MyModel(nn.Module):

    def __init__(self):
        super().__init__()

        self.fc1 = nn.Linear(3, 4)
        self.fc2 = nn.Linear(4, 4)   # Layer 추가
        self.fc3 = nn.Linear(4, 2)

        self.relu = nn.ReLU()

    def forward(self, x):

        print("Input :", x.shape)

        x = self.fc1(x)
        print("fc1   :", x.shape)

        x = self.relu(x)
        print("ReLU1 :", x.shape)

        x = self.fc2(x)
        print("fc2   :", x.shape)

        x = self.relu(x)
        print("ReLU2 :", x.shape)

        x = self.fc3(x)
        print("fc3   :", x.shape)

        return x


# Model 생성
model = MyModel()


# Input
x = torch.tensor([
    [1.0, 2.0, 3.0]
])


# Forward
output = model(x)


# Model 구조
print("\n===== Model =====")
print(model)


# Output
print("\n===== Output =====")
print(output)


# Parameter 확인
print("\n===== Parameters =====")

for name, param in model.named_parameters():
    print(
        name,
        list(param.shape),
        "count =", param.numel()
    )


# 전체 Parameter 개수
total_params = sum(
    p.numel() for p in model.parameters()
)

print("\nTotal Parameters:", total_params)


