import torch
import torch.nn as nn
# x = torch.tensor([1.0, 2.0, 3.0])

# W = torch.tensor([
#     [0.5, 0.3, 0.2],
#     [0.1, 0.4, 0.7]
# ])

# b = torch.tensor([0.1, 0.2])

# z = torch.matmul(W, x) + b

# output = torch.relu(z)


# # Simple Neural Network 모듈화
# class SimpleNetwork(nn.Module):
#     def __init__(self):
#         super().__init__()

#         # 기존: nn.Linear(3, 4)
#         # 변경: 3개의 입력을 받아 8개의 Hidden Feature 생성
#         self.fc1 = nn.Linear(3, 8)

#         self.relu = nn.ReLU()

#         # fc1이 8개를 출력하므로
#         # fc2는 반드시 8개를 입력으로 받아야 함.
#         self.fc2 = nn.Linear(8, 2)

#     def forward(self, x):
#         x = self.fc1(x)
#         x = self.relu(x)
#         x = self.fc2(x)

#         return x

# # Model 객체 생성
# model = SimpleNetwork()

# # input tensor 생성
# # batch = 1, input feature = 3
# x = torch.tensor([[1.0, 2.0, 3.0]], dtype=torch.float32)

# # Forward 실행
# output = model(x)

# # 5. 결과 확인
# print('Model Structure')
# print(model)
# print()

# print('Input: ')
# print(x)

# print('Input Shape:')
# print(x.shape)
# print()

# print('Output: ')
# print(output)

# print('Output Shape:')
# print(output.shape)


# # 1. Network 정의
# class BiggerNetwork(nn.Module):
#     def __init__(self):
#         super().__init__()

#         # input 3 -> hidden 8
#         self.fc1 = nn.Linear(3, 8)

#         # hiddeen 8 -> hidden 4
#         self.fc2 = nn.Linear(8, 4)

#         # hidden 4 -> Output 2
#         self.fc3 = nn.Linear(4, 2)

#         # Activation Function 
#         self.relu = nn.ReLU()

#     def forward(self, x):

#         # 3 -> 8
#         x = self.fc1(x)
#         x = self.relu(x)

#         # 8 -> 4
#         x = self.fc2(x)
#         x = self.relu(x)

#         # 4 -> 2
#         x = self.fc3(x)

#         return x

# # Model 객체 생성
# model = BiggerNetwork()

# # Input Tensor 생성
# x = torch.tensor([[1.0, 2.0, 3.0]], 
#                  dtype=torch.float32)

# # Forward 실행
# output = model(x)

# # 결과 확인
# print('Model Structure')
# print(model)
# print()

# print('Input: ')
# print(x)
# print('Input Shape:')
# print(x.shape)
# print()

# print('Output: ')
# print(output)
# print('Output Shape:')
# print(output.shape)


# -------------------------------------------------
# 1. Neural Network 정의
# -------------------------------------------------
class SimpleNetwork(nn.Module):

    def __init__(self):
        super().__init__()

        self.fc1 = nn.Linear(3, 4)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(4, 2)

    def forward(self, x):

        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)

        return x


# -------------------------------------------------
# 2. Model 생성
# -------------------------------------------------
model = SimpleNetwork()


# -------------------------------------------------
# 3. 서로 다른 Input Tensor 생성
# -------------------------------------------------
x1 = torch.tensor(
    [1.0, 2.0, 3.0]
)

x2 = torch.tensor(
    [3.0, 2.0, 1.0]
)


# -------------------------------------------------
# 4. 같은 Model에 서로 다른 Input 전달
# -------------------------------------------------
output1 = model(x1)
output2 = model(x2)


# -------------------------------------------------
# 5. 결과 확인
# -------------------------------------------------
print("Input 1 :", x1)
print("Output 1:", output1)

print()

print("Input 2 :", x2)
print("Output 2:", output2)