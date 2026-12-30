# mission 1.
# step 00 Base code 실행
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import TensorDataset, DataLoader
import matplotlib.pyplot as plt

torch.manual_seed(0)
print("PyTorch Version:", torch.__version__)

# step 01 Training Data 만들기
x = torch.tensor([[1.0], [2.0], [3.0], [4.0], [5.0], [6.0], [7.0], [8.0]])
y = torch.tensor([[3.0], [5.0], [7.0], [9.0], [11.0], [13.0], [15.0], [17.0]])

print("x_shape:", x.shape)
print('y_shape:', y.shape)
print(x)
print(y)

# step 02 TensorDataset 만들기
dataset = TensorDataset(x, y)
print("Dataset Size:", len(dataset))
x_sample, y_sample = dataset[0]
print("x:", x_sample)
print('y:', y_sample)

# step 03 DataLoader 만들기
train_loader = DataLoader(dataset, batch_size=2, shuffle=True)

for x_batch, y_batch in train_loader:
    print('x_batch:', x_batch)
    print('y_batch:', y_batch)
    print('x_shape:', x_batch.shape)
    print('y_shape:', y_batch.shape)
    # break


# step 04 Model 만들기
model = nn.Linear(in_features=1, out_features=1)
print('=' * 30)
print(model)
print('Weight:', model.weight.data)
print('Bias:', model.bias.data)


# step 05 Forward 실행하기
# print('=' * 30)
# for x_batch, y_batch in train_loader:
#     prediction = model(x_batch)
#     print('x_batch.shape:', x_batch.shape)
#     print('prediction shape:', prediction.shape)
#     print('y_batch.shape:', y_batch.shape)
#     print('Prediction:', prediction)
#     break



# step 06 Loss Function 추가하기
criterion = nn.MSELoss()

# for x_batch, y_batch in train_loader:
#     prediction = model(x_batch)
#     loss = criterion(prediction, y_batch)
#     print('Prediction:', prediction)
#     print('Target:', y_batch)
#     print('Loss:', loss.item())
#     break


# # step 07 Optimizer 추가하기
optimizer = optim.SGD(model.parameters(), lr=0.01)

# # step 08 Batch 하나 학습하기
weight_list = [model.weight.item()]
bias_list = [model.bias.item()]
# for x_batch, y_batch in train_loader:
#     optimizer.zero_grad()
#     prediction = model(x_batch)
#     loss = criterion(prediction, y_batch)
#     loss.backward()
#     optimizer.step()
#     print('Loss:', loss.item())
#     weight_list.append(model.weight.item())
#     bias_list.append(model.bias.item())
#     break

# print('-'* 30)
# print('weight:', weight_list)
# print('bias:', bias_list)


# # step 09 Parameter 변화 확인



# # step 10 여러 Epoch 학습하기
# num_epochs = 100

# for epoch in range(num_epochs):
#     for x_batch, y_batch in train_loader:
#         optimizer.zero_grad()
#         prediction = model(x_batch)
#         loss = criterion(prediction, y_batch)
#         loss.backward()
#         optimizer.step()

# step 11 Epoch 평균 Loss 계산하기
num_epochs = 100
# step 12 Loss History 저장하기
loss_history = []

for epoch in range(num_epochs):
    running_loss = 0.0
    for x_batch, y_batch in train_loader:
        optimizer.zero_grad()
        prediction = model(x_batch)
        loss = criterion(prediction, y_batch)
        loss.backward()
        optimizer.step()
        running_loss += loss.item()
        weight_list.append(model.weight.item())
        bias_list.append(model.bias.item())

    epoch_loss = running_loss / len(train_loader)
    print(f"Epoch {epoch+1:3d} | Loss: {epoch_loss:.6f}")
    

    # Epoch가 끝나는 위치에 추가
    loss_history.append(epoch_loss)

y = y.squeeze()
print("prediction:", prediction.shape)
print("target:", y_batch.shape)


print(loss_history[:5])
print(loss_history[-5:])
print('weight:', weight_list[-1])
print('bias:', bias_list[-1])

# Loss Curve 그리기
plt.figure(figsize=(8, 5))
plt.plot(loss_history)
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.title('Training Loss')
plt.grid(True)
plt.show()



# 그래프 해석




# # step 14 Weight와 Bias 확인하기
# print(model.weight.data)
# print(model.bias.data)


# step 15 새로운 데이터 예측하기
new_x = torch.tensor([[6.0], [7.0], [10.0]])

model.eval()
with torch.no_grad():
    prediction = model(new_x)

print(prediction)


# step 16 Prediction과 실제값 비교하기





# 5  추가 Challenge