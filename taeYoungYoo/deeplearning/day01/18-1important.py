import torch
import torch.nn as nn

from torch.utils.data import (
    TensorDataset,
    DataLoader
)


torch.manual_seed(42)


# --------------------------------------------------
# 1. Data
# y = 2x + 1
# --------------------------------------------------

x = torch.tensor([
    [1.0],
    [2.0],
    [3.0],
    [4.0],
    [5.0],
    [6.0]
])

y = torch.tensor([
    [3.0],
    [5.0],
    [7.0],
    [9.0],
    [11.0],
    [13.0]
])


# --------------------------------------------------
# 2. Dataset
# --------------------------------------------------

dataset = TensorDataset(
    x,
    y
)


# --------------------------------------------------
# 3. DataLoader
# --------------------------------------------------

dataloader = DataLoader(
    dataset,
    batch_size=2,
    shuffle=True
)


# --------------------------------------------------
# 4. Model
# --------------------------------------------------

class SimpleModel(nn.Module):

    def __init__(self):

        super().__init__()

        self.linear = nn.Linear(
            1,
            1
        )


    def forward(self, x):

        return self.linear(x)


model = SimpleModel()


# --------------------------------------------------
# 5. Loss
# --------------------------------------------------

criterion = nn.MSELoss()


# --------------------------------------------------
# 6. Optimizer
# --------------------------------------------------

optimizer = torch.optim.SGD(
    model.parameters(),
    lr=0.01
)


# --------------------------------------------------
# 7. Training Loop
# --------------------------------------------------

epochs = 200

loss_history = []


for epoch in range(epochs):

    epoch_loss = 0.0

    for x_batch, y_batch in dataloader:

        # 1. Gradient 초기화
        optimizer.zero_grad()

        # 2. Forward
        prediction = model(
            x_batch
        )

        # 3. Loss
        loss = criterion(
            prediction,
            y_batch
        )

        # 4. Backward
        loss.backward()

        # 5. Parameter Update
        optimizer.step()

        # Batch Loss 누적
        epoch_loss += loss.item()


    # Epoch 평균 Loss
    epoch_loss /= len(dataloader)

    # Loss 저장
    loss_history.append(
        epoch_loss
    )


    # 10 Epoch마다 출력
    if epoch % 10 == 0:

        print(
            f"Epoch {epoch:3d}",
            f"Loss {epoch_loss:.4f}"
        )