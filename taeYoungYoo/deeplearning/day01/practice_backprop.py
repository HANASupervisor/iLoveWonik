import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import TensorDataset, DataLoader
import matplotlib.pyplot as plt

# 기본 seed 지정하기
torch.manual_seed(42)

# step 01 Training Data 만들기
x = torch.tensor([[1.0], [2.0], [3.0], [4.0], [5.0], [6.0], [7.0], [8.0]])
y = torch.tensor([[3.0], [5.0], [7.0], [9.0], [11.0], [13.0], [15.0], [17.0]])

print(x.shape)
print(y.shape)


# step 02 TensorDataset 만들기
dataset = TensorDataset(x, y)
print("Dataset Size:", len(dataset))
x_sample, y_sample = dataset[0]
print('x:', x_sample)
print('y:', y_sample)


# step 03 DataLoader 만들기
train_loader = DataLoader(dataset, batch_size=2, shuffle=True)


# step 04 Model 만들기 
model = nn.Linear(in_features=1, out_features=1)
print('초기 모델 weight:', model.weight.data)
print('초기 모델 Bias:', model.bias.data)

# Step 05 Loss Function 정의
criterion = nn.MSELoss()


for learn_r in [0.001, 0.01, 0.1]:
    optimizer = optim.SGD(model.parameters(), lr=learn_r)

    # 가중치, 편차 저장하는 리스트
    weight_list = [model.weight.item()]
    bias_list = [model.bias.item()]

    num_epochs = 100
    loss_history = []

    for epoch in range(num_epochs):
        running_loss = 0.0
        for x_batch, y_batch in train_loader:
            optimizer.zero_grad()
            prediction = model.forward(x_batch)
            loss = criterion(prediction, y_batch)
            print(f"loss: {loss}")
            loss.backward()
            optimizer.step()
            running_loss += loss.item()
            weight_list.append(model.weight.item())
            bias_list.append(model.bias.item())
            