import torch
import torch.nn as nn
import torch.optim as optim
import matplotlib.pyplot as plt


# =========================================================
# 1. 재현 가능한 실험을 위한 Seed 설정
# =========================================================

torch.manual_seed(42)


# =========================================================
# 2. Training Dataset 생성
#    y = 2x + 1
# =========================================================

x = torch.linspace(0, 10, 100).reshape(-1, 1)

y = 2 * x + 1


print("===== Dataset 확인 =====")

print("x shape :", x.shape)
print("y shape :", y.shape)

print()

print("처음 5개 데이터")

for i in range(5):
    print(
        f"x = {x[i].item():.2f}, "
        f"y = {y[i].item():.2f}"
    )


# =========================================================
# 3. Model 생성 함수
# =========================================================

def create_model():

    # 모든 실험을 동일한 초기 Weight / Bias에서 시작
    torch.manual_seed(42)

    # Linear Regression Model
    model = nn.Linear(1, 1)

    # Loss Function
    criterion = nn.MSELoss()

    # Optimizer
    optimizer = optim.SGD(
        model.parameters(),
        lr=0.01
    )

    return model, criterion, optimizer


# =========================================================
# 4. Training 함수
# =========================================================

def train(num_epochs):

    # 매 실험마다 새로운 Model 생성
    model, criterion, optimizer = create_model()

    # Epoch별 Loss 저장
    losses = []

    for epoch in range(num_epochs):

        # ---------------------------------------------
        # 1. Forward
        # ---------------------------------------------

        prediction = model(x)


        # ---------------------------------------------
        # 2. Loss 계산
        # ---------------------------------------------

        loss = criterion(
            prediction,
            y
        )


        # ---------------------------------------------
        # 3. Gradient 초기화
        # ---------------------------------------------

        optimizer.zero_grad()


        # ---------------------------------------------
        # 4. Backward
        # ---------------------------------------------

        loss.backward()


        # ---------------------------------------------
        # 5. Weight / Bias Update
        # ---------------------------------------------

        optimizer.step()


        # ---------------------------------------------
        # 6. Loss 저장
        # ---------------------------------------------

        losses.append(
            loss.item()
        )


    return model, losses


# =========================================================
# 5. Epoch = 10 실험
# =========================================================
EPOCH_10 = 5
EPOCH_50 = 10
EPOCH_100 = 15

model_10, loss_10 = train(EPOCH_10)

print()
print("================================")
print(f"{EPOCH_10} Epoch Training Result")
print("================================")

print(
    "Final Loss :",
    loss_10[-1]
)

print(
    "Weight :",
    model_10.weight.item()
)

print(
    "Bias :",
    model_10.bias.item()
)


# =========================================================
# 6. Epoch = 50 실험
# =========================================================

model_50, loss_50 = train(EPOCH_50)

print()
print("================================")
print(f"{EPOCH_50} Epoch Training Result")
print("================================")

print(
    "Final Loss :",
    loss_50[-1]
)

print(
    "Weight :",
    model_50.weight.item()
)

print(
    "Bias :",
    model_50.bias.item()
)


# =========================================================
# 7. Epoch = 100 실험
# =========================================================

model_100, loss_100 = train(EPOCH_100)

print()
print("================================")
print(f"{EPOCH_100} Epoch Training Result")
print("================================")

print(
    "Final Loss :",
    loss_100[-1]
)

print(
    "Weight :",
    model_100.weight.item()
)

print(
    "Bias :",
    model_100.bias.item()
)


# =========================================================
# 8. Prediction 비교
#    x = 5 → 정답은 y = 11
# =========================================================

test_x = torch.tensor(
    [[5.0]]
)

with torch.no_grad():

    pred_10 = model_10(
        test_x
    )

    pred_50 = model_50(
        test_x
    )

    pred_100 = model_100(
        test_x
    )


print()
print("================================")
print("Prediction 비교")
print("================================")

print(
    "정답 :",
    11.0
)

print(
    f"{EPOCH_10} Epoch Prediction :",
    pred_10.item()
)

print(
    f"{EPOCH_50} Epoch Prediction :",
    pred_50.item()
)

print(
    f"{EPOCH_100} Epoch Prediction :",
    pred_100.item()
)


# =========================================================
# 9. 전체 결과 표 형태로 출력
# =========================================================

print()
print("==============================================================")
print("Epoch 비교 결과")
print("==============================================================")

print(
    f"{'Epoch':<10}"
    f"{'Final Loss':<20}"
    f"{'Weight':<15}"
    f"{'Bias':<15}"
    f"{'Prediction(x=5)':<20}"
)

print("-" * 80)

print(
    f"{10:<10}"
    f"{loss_10[-1]:<20.6f}"
    f"{model_10.weight.item():<15.6f}"
    f"{model_10.bias.item():<15.6f}"
    f"{pred_10.item():<20.6f}"
)

print(
    f"{50:<10}"
    f"{loss_50[-1]:<20.6f}"
    f"{model_50.weight.item():<15.6f}"
    f"{model_50.bias.item():<15.6f}"
    f"{pred_50.item():<20.6f}"
)

print(
    f"{100:<10}"
    f"{loss_100[-1]:<20.6f}"
    f"{model_100.weight.item():<15.6f}" 
    f"{model_100.bias.item():<15.6f}"
    f"{pred_100.item():<20.6f}"
)


# =========================================================
# 10. Loss Curve 비교
# =========================================================

plt.figure(
    figsize=(10, 6)
)

plt.plot(
    loss_10,
    label="10 Epochs"
)

plt.plot(
    loss_50,
    label="50 Epochs"
)

plt.plot(
    loss_100,
    label="100 Epochs"
)

plt.xlabel(
    "Epoch"
)

plt.ylabel(
    "Loss"
)

plt.title(
    "Training Loss by Epoch"
)

plt.legend()

plt.grid()

plt.show()


# =========================================================
# 11. Prediction 결과 시각화
# =========================================================

with torch.no_grad():

    prediction_10_all = model_10(x)

    prediction_50_all = model_50(x)

    prediction_100_all = model_100(x)


plt.figure(
    figsize=(10, 6)
)

plt.scatter(
    x.numpy(),
    y.numpy(),
    label="Target"
)

plt.plot(
    x.numpy(),
    prediction_10_all.numpy(),
    label="10 Epochs"
)

plt.plot(
    x.numpy(),
    prediction_50_all.numpy(),
    label="50 Epochs"
)

plt.plot(
    x.numpy(),
    prediction_100_all.numpy(),
    label="100 Epochs"
)

plt.xlabel(
    "x"
)

plt.ylabel(
    "y"
)

plt.title(
    "Prediction Comparison by Epoch"
)

plt.legend()

plt.grid()

plt.show()