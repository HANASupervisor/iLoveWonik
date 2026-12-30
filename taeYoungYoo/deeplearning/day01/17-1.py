import torch
import torch.nn as nn

from torch.utils.data import (
    TensorDataset,
    DataLoader
)

torch.manual_seed(42)


# 1. Data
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


# 2. Dataset
dataset = TensorDataset(
    x,
    y
)


# 3. DataLoader
dataloader = DataLoader(
    dataset,
    batch_size=2,
    shuffle=False
)


# 4. Model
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


# 5. Loss Function
criterion = nn.MSELoss()


# 6. Optimizer
optimizer = torch.optim.SGD(
    model.parameters(),
    lr=0.01
)


# 7. Before Training
print(
    "Before Weight:",
    model.linear.weight.item()
)

print(
    "Before Bias:",
    model.linear.bias.item()
)


# 8. One Batch Training
for x_batch, y_batch in dataloader:

    # Gradient 초기화
    optimizer.zero_grad()

    # Forward
    prediction = model(
        x_batch
    )

    # Loss
    loss = criterion(
        prediction,
        y_batch
    )

    # Backward
    loss.backward()

    # Gradient 확인
    print(
        "Weight Gradient:",
        model.linear.weight.grad
    )

    print(
        "Bias Gradient:",
        model.linear.bias.grad
    )

    # Parameter Update
    optimizer.step()

    print("Prediction:")
    print(prediction)

    print("Target:")
    print(y_batch)

    print(
        "Loss:",
        loss.item()
    )

    # 첫 Batch만 학습
    break


# 9. After Training
print(
    "After Weight:",
    model.linear.weight.item()
)

print(
    "After Bias:",
    model.linear.bias.item()
)




############# 6-2 #################
import torch
import torch.nn as nn

from torch.utils.data import (
    TensorDataset,
    DataLoader
)


# ============================================================
# 0. Seed 고정
# ============================================================

torch.manual_seed(42)


# ============================================================
# 1. Data 준비
# ============================================================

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


print("x:")
print(x)

print("\ny:")
print(y)


# ============================================================
# 2. Dataset 만들기
# ============================================================

dataset = TensorDataset(
    x,
    y
)

print("\nDataset Size:")
print(len(dataset))


# ============================================================
# 3. DataLoader 만들기
# ============================================================

dataloader = DataLoader(
    dataset,
    batch_size=2,
    shuffle=False
)

print("\nNumber of Batches:")
print(len(dataloader))


# ============================================================
# 4. Model 정의
# ============================================================

class SimpleModel(nn.Module):

    def __init__(self):

        super().__init__()

        self.linear = nn.Linear(
            in_features=1,
            out_features=1
        )

    def forward(self, x):

        return self.linear(x)


# ============================================================
# 5. Model 객체 생성
# ============================================================

model = SimpleModel()

print("\nModel:")
print(model)


# ============================================================
# 6. Loss Function 생성
# ============================================================

criterion = nn.MSELoss()

print("\nLoss Function:")
print(criterion)


# ============================================================
# 7. Optimizer 생성
# ============================================================

optimizer = torch.optim.SGD(
    model.parameters(),
    lr=0.01
)

print("\nOptimizer:")
print(optimizer)


# ============================================================
# 8. 학습 전 Parameter 확인
# ============================================================

print("\n==============================")
print("Before Training")
print("==============================")

print(
    "Weight:",
    model.linear.weight.item()
)

print(
    "Bias:",
    model.linear.bias.item()
)


# 학습 전 Parameter 저장
before_weight = model.linear.weight.item()
before_bias = model.linear.bias.item()


# ============================================================
# 9. 첫 번째 Batch 하나만 Training
# ============================================================

for x_batch, y_batch in dataloader:

    print("\n==============================")
    print("Batch Data")
    print("==============================")

    print("x_batch:")
    print(x_batch)

    print("\ny_batch:")
    print(y_batch)


    # --------------------------------------------------------
    # Batch Shape 확인
    # --------------------------------------------------------

    print("\nx_batch Shape:")
    print(x_batch.shape)

    print("\ny_batch Shape:")
    print(y_batch.shape)


    # ========================================================
    # Step 1. Gradient 초기화
    # ========================================================

    optimizer.zero_grad()

    print("\n==============================")
    print("Step 1. zero_grad()")
    print("==============================")

    print("Gradient 초기화 완료")


    # ========================================================
    # Step 2. Forward
    # ========================================================

    prediction = model(
        x_batch
    )

    print("\n==============================")
    print("Step 2. Forward")
    print("==============================")

    print("Prediction:")
    print(prediction)

    print("\nPrediction Shape:")
    print(prediction.shape)


    # ========================================================
    # Step 3. Loss 계산
    # ========================================================

    loss = criterion(
        prediction,
        y_batch
    )

    print("\n==============================")
    print("Step 3. Loss")
    print("==============================")

    print(
        "Loss:",
        loss.item()
    )


    # ========================================================
    # Step 4. Backward
    # ========================================================

    loss.backward()

    print("\n==============================")
    print("Step 4. Backward")
    print("==============================")

    print(
        "Weight Gradient:",
        model.linear.weight.grad
    )

    print(
        "Bias Gradient:",
        model.linear.bias.grad
    )


    # ========================================================
    # Parameter Update 직전 값
    # ========================================================

    print("\n------------------------------")
    print("Before optimizer.step()")
    print("------------------------------")

    print(
        "Weight:",
        model.linear.weight.item()
    )

    print(
        "Bias:",
        model.linear.bias.item()
    )


    # ========================================================
    # Step 5. Parameter Update
    # ========================================================

    optimizer.step()

    print("\n==============================")
    print("Step 5. optimizer.step()")
    print("==============================")

    print(
        "Updated Weight:",
        model.linear.weight.item()
    )

    print(
        "Updated Bias:",
        model.linear.bias.item()
    )


    # ========================================================
    # Batch 하나만 학습
    # ========================================================

    break


# ============================================================
# 10. 학습 후 Parameter 확인
# ============================================================

after_weight = model.linear.weight.item()
after_bias = model.linear.bias.item()


print("\n==============================")
print("After Training")
print("==============================")

print(
    "Weight:",
    after_weight
)

print(
    "Bias:",
    after_bias
)


# ============================================================
# 11. Parameter 변화 비교
# ============================================================

print("\n==============================")
print("Parameter Comparison")
print("==============================")

print(
    "Weight:",
    before_weight,
    "→",
    after_weight
)

print(
    "Bias:",
    before_bias,
    "→",
    after_bias
)


print("\nWeight Change:")

print(
    after_weight
    -
    before_weight
)


print("\nBias Change:")

print(
    after_bias
    -
    before_bias
)


################### 6-3 ######################
import torch
import torch.nn as nn

from torch.utils.data import (
    TensorDataset,
    DataLoader
)


# ============================================================
# 1. Seed
# ============================================================

torch.manual_seed(42)


# ============================================================
# 2. Data
# ============================================================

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


# ============================================================
# 3. Dataset
# ============================================================

dataset = TensorDataset(
    x,
    y
)


# ============================================================
# 4. DataLoader
# ============================================================

dataloader = DataLoader(
    dataset,
    batch_size=2,
    shuffle=False
)


# ============================================================
# 5. Model
# ============================================================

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


# ============================================================
# 6. Loss
# ============================================================

criterion = nn.MSELoss()


# ============================================================
# 7. Optimizer
# ============================================================

optimizer = torch.optim.SGD(
    model.parameters(),
    lr=0.01
)


# ============================================================
# 8. Before Training
# ============================================================

print("================================")
print("Before Training")
print("================================")

print(
    "Weight:",
    model.linear.weight.item()
)

print(
    "Bias:",
    model.linear.bias.item()
)


# ============================================================
# 9. One Batch Training
# ============================================================

for x_batch, y_batch in dataloader:

    print("\n================================")
    print("Batch")
    print("================================")

    print("x_batch:")
    print(x_batch)

    print("\ny_batch:")
    print(y_batch)


    # --------------------------------------------------------
    # Step 1. Gradient 초기화
    # --------------------------------------------------------

    optimizer.zero_grad()


    # --------------------------------------------------------
    # Step 2. Forward
    # --------------------------------------------------------

    prediction = model(
        x_batch
    )

    print("\nPrediction:")
    print(prediction)


    # --------------------------------------------------------
    # Step 3. Loss
    # --------------------------------------------------------

    loss = criterion(
        prediction,
        y_batch
    )

    print("\nLoss:")
    print(loss.item())


    # --------------------------------------------------------
    # Step 4. Backward
    # --------------------------------------------------------

    loss.backward()


    # --------------------------------------------------------
    # Gradient 확인
    # --------------------------------------------------------

    print("\n================================")
    print("Gradient")
    print("================================")

    print(
        "Weight Gradient:"
    )

    print(
        model.linear.weight.grad
    )

    print(
        "Bias Gradient:"
    )

    print(
        model.linear.bias.grad
    )


    # --------------------------------------------------------
    # Update 전 Parameter
    # --------------------------------------------------------

    print("\n================================")
    print("Before optimizer.step()")
    print("================================")

    print(
        "Weight:",
        model.linear.weight.item()
    )

    print(
        "Bias:",
        model.linear.bias.item()
    )


    # --------------------------------------------------------
    # Step 5. Parameter Update
    # --------------------------------------------------------

    optimizer.step()


    # --------------------------------------------------------
    # Update 후 Parameter
    # --------------------------------------------------------

    print("\n================================")
    print("After optimizer.step()")
    print("================================")

    print(
        "Weight:",
        model.linear.weight.item()
    )

    print(
        "Bias:",
        model.linear.bias.item()
    )


    # 첫 번째 Batch만 확인
    break

