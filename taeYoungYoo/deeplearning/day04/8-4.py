#   Mini 실습 ④ — 틀린 Prediction 찾아보기

import torch
import torch.nn as nn
import torch.optim as optim
import matplotlib.pyplot as plt

from torchvision import datasets, transforms
from torch.utils.data import DataLoader

from collections import Counter


# =========================================================
# 1. 실험 환경 설정
# =========================================================

SEED = 42
BATCH_SIZE = 64
LEARNING_RATE = 0.001
EPOCHS = 5

# 화면에 확인할 틀린 Sample 개수
NUM_WRONG_SAMPLES = 10


torch.manual_seed(SEED)


# =========================================================
# 2. MNIST Dataset 준비
# =========================================================

transform = transforms.ToTensor()


train_dataset = datasets.MNIST(
    root="./data",
    train=True,
    download=True,
    transform=transform
)


test_dataset = datasets.MNIST(
    root="./data",
    train=False,
    download=True,
    transform=transform
)


# =========================================================
# 3. DataLoader 준비
# =========================================================

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True
)


test_loader = DataLoader(
    test_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False
)


# =========================================================
# 4. DNN Model 정의
#
# MNIST Image
# [Batch, 1, 28, 28]
#          ↓
#       Flatten
#          ↓
# [Batch, 784]
#          ↓
# Linear(784 → 128)
#          ↓
#        ReLU
#          ↓
# Linear(128 → 10)
#          ↓
# [Batch, 10]
# =========================================================

class Net(nn.Module):

    def __init__(self):

        super().__init__()

        self.fc1 = nn.Linear(
            28 * 28,
            128
        )

        self.relu = nn.ReLU()

        self.fc2 = nn.Linear(
            128,
            10
        )


    def forward(self, x):

        # ---------------------------------------------
        # Input
        # [Batch, 1, 28, 28]
        # ---------------------------------------------

        x = x.view(
            x.size(0),
            -1
        )

        # [Batch, 784]

        x = self.fc1(x)

        # [Batch, 128]

        x = self.relu(x)

        # [Batch, 128]

        x = self.fc2(x)

        # [Batch, 10]

        return x


# =========================================================
# 5. Model / Loss / Optimizer 준비
# =========================================================

model = Net()


criterion = nn.CrossEntropyLoss()


optimizer = optim.Adam(
    model.parameters(),
    lr=LEARNING_RATE
)


# =========================================================
# 6. Training
#
# 틀린 Prediction을 확인하려면
# 먼저 어느 정도 학습된 Model이 필요함
# =========================================================

print()
print("=" * 70)
print("MNIST DNN Training")
print("=" * 70)

print(
    "Model Structure : "
    "784 → 128 → 10"
)

print(
    f"Batch Size      : "
    f"{BATCH_SIZE}"
)

print(
    f"Learning Rate   : "
    f"{LEARNING_RATE}"
)

print(
    f"Epochs          : "
    f"{EPOCHS}"
)

print("=" * 70)


loss_history = []


for epoch in range(EPOCHS):

    model.train()

    total_loss = 0.0


    # -----------------------------------------------------
    # Batch Loop
    # -----------------------------------------------------

    for x, y in train_loader:

        # =============================================
        # Step 1
        # Gradient 초기화
        # =============================================

        optimizer.zero_grad()


        # =============================================
        # Step 2
        # Forward
        # =============================================

        output = model(x)


        # =============================================
        # Step 3
        # Loss 계산
        # =============================================

        loss = criterion(
            output,
            y
        )


        # =============================================
        # Step 4
        # Backward
        # =============================================

        loss.backward()


        # =============================================
        # Step 5
        # Parameter Update
        # =============================================

        optimizer.step()


        # Batch Loss 누적
        total_loss += loss.item()


    # -----------------------------------------------------
    # Epoch 평균 Loss
    # -----------------------------------------------------

    avg_loss = (
        total_loss /
        len(train_loader)
    )


    loss_history.append(
        avg_loss
    )


    print(
        f"Epoch "
        f"[{epoch + 1}/{EPOCHS}] "
        f"Loss: {avg_loss:.4f}"
    )


print()
print("Training 완료")


# =========================================================
# 7. Test Batch 하나의 Shape 확인
# =========================================================

print()
print("=" * 70)
print("Test Batch Shape 확인")
print("=" * 70)


model.eval()


with torch.no_grad():

    for x, y in test_loader:

        output = model(x)

        prediction = torch.argmax(
            output,
            dim=1
        )

        print(
            "Input Shape      :",
            x.shape
        )

        print(
            "Output Shape     :",
            output.shape
        )

        print(
            "Prediction Shape :",
            prediction.shape
        )

        print(
            "Target Shape     :",
            y.shape
        )

        break


# =========================================================
# 8. Prediction과 Target 비교
# =========================================================

print()
print("=" * 70)
print("Prediction / Target 비교")
print("=" * 70)


with torch.no_grad():

    for x, y in test_loader:

        output = model(x)

        prediction = torch.argmax(
            output,
            dim=1
        )


        # -------------------------------------------------
        # 앞의 10개 Sample 확인
        # -------------------------------------------------

        print(
            "Prediction:",
            prediction[:10].tolist()
        )

        print(
            "Target    :",
            y[:10].tolist()
        )


        # Correct 여부
        correct_mask = (
            prediction == y
        )


        # Wrong 여부
        wrong_mask = (
            prediction != y
        )


        print(
            "Correct?  :",
            correct_mask[:10].tolist()
        )

        print(
            "Wrong?    :",
            wrong_mask[:10].tolist()
        )

        break


# =========================================================
# 9. 현재 Batch에서 틀린 Index 찾기
# =========================================================

wrong_indices = torch.where(
    prediction != y
)[0]


print()
print("=" * 70)
print("현재 Batch에서 틀린 Index")
print("=" * 70)

print(
    wrong_indices
)


# =========================================================
# 10. 현재 Batch에서 첫 번째 틀린 Sample 확인
# =========================================================

if len(wrong_indices) > 0:

    idx = wrong_indices[0]


    print()
    print("=" * 70)
    print("첫 번째 Wrong Prediction")
    print("=" * 70)

    print(
        "Index:",
        idx.item()
    )

    print(
        "Target:",
        y[idx].item()
    )

    print(
        "Prediction:",
        prediction[idx].item()
    )


    # -----------------------------------------------------
    # 실제 이미지 확인
    # -----------------------------------------------------

    image = x[idx].squeeze()


    plt.figure(
        figsize=(4, 4)
    )

    plt.imshow(
        image,
        cmap="gray"
    )

    plt.title(
        f"Target: {y[idx].item()} / "
        f"Prediction: {prediction[idx].item()}"
    )

    plt.axis("off")

    plt.tight_layout()

    plt.show()


else:

    print(
        "현재 Batch에는 틀린 Prediction이 없습니다."
    )


# =========================================================
# 11. Test Dataset 전체 Accuracy / Wrong 개수 계산
# =========================================================

model.eval()


correct = 0
wrong = 0
total = 0


with torch.no_grad():

    for x, y in test_loader:

        output = model(x)

        prediction = torch.argmax(
            output,
            dim=1
        )


        correct += (
            prediction == y
        ).sum().item()


        wrong += (
            prediction != y
        ).sum().item()


        total += y.size(0)


accuracy = correct / total

error_rate = wrong / total


print()
print("=" * 70)
print("전체 Test Dataset 평가 결과")
print("=" * 70)

print(
    f"Total Samples : "
    f"{total}"
)

print(
    f"Correct       : "
    f"{correct}"
)

print(
    f"Wrong         : "
    f"{wrong}"
)

print(
    f"Accuracy      : "
    f"{accuracy * 100:.2f}%"
)

print(
    f"Error Rate    : "
    f"{error_rate * 100:.2f}%"
)


# =========================================================
# 12. 틀린 Sample 여러 개 수집
# =========================================================

wrong_images = []
wrong_targets = []
wrong_predictions = []


model.eval()


with torch.no_grad():

    for x, y in test_loader:

        output = model(x)

        prediction = torch.argmax(
            output,
            dim=1
        )


        # -------------------------------------------------
        # Prediction != Target인 위치
        # -------------------------------------------------

        wrong_indices = torch.where(
            prediction != y
        )[0]


        for idx in wrong_indices:

            wrong_images.append(
                x[idx].cpu()
            )

            wrong_targets.append(
                y[idx].item()
            )

            wrong_predictions.append(
                prediction[idx].item()
            )


            # 원하는 개수만 수집
            if (
                len(wrong_images)
                >= NUM_WRONG_SAMPLES
            ):
                break


        if (
            len(wrong_images)
            >= NUM_WRONG_SAMPLES
        ):
            break


print()
print("=" * 70)

print(
    f"틀린 Sample "
    f"{len(wrong_images)}개 수집 완료"
)

print("=" * 70)


# =========================================================
# 13. 수집된 Wrong Prediction 출력
# =========================================================

for i in range(
    len(wrong_images)
):

    print(
        f"Sample {i + 1:2d} "
        f"| Target = "
        f"{wrong_targets[i]} "
        f"| Prediction = "
        f"{wrong_predictions[i]}"
    )


# =========================================================
# 14. 틀린 이미지 하나씩 확인
# =========================================================

for i in range(
    len(wrong_images)
):

    plt.figure(
        figsize=(4, 4)
    )

    plt.imshow(
        wrong_images[i].squeeze(),
        cmap="gray"
    )

    plt.title(
        f"Wrong Sample {i + 1}\n"
        f"Target: {wrong_targets[i]} / "
        f"Prediction: {wrong_predictions[i]}"
    )

    plt.axis("off")

    plt.tight_layout()

    plt.show()


# =========================================================
# 15. 어떤 숫자를 어떤 숫자로 많이 틀렸는지 분석
# =========================================================

wrong_pairs = []


model.eval()


with torch.no_grad():

    for x, y in test_loader:

        output = model(x)

        prediction = torch.argmax(
            output,
            dim=1
        )


        wrong_indices = torch.where(
            prediction != y
        )[0]


        for idx in wrong_indices:

            # ---------------------------------------------
            # (실제 정답, 모델 Prediction)
            # ---------------------------------------------

            wrong_pairs.append(
                (
                    y[idx].item(),
                    prediction[idx].item()
                )
            )


# ---------------------------------------------------------
# 틀린 조합의 빈도 계산
# ---------------------------------------------------------

counter = Counter(
    wrong_pairs
)


# ---------------------------------------------------------
# 가장 많이 틀린 조합 Top 10
# ---------------------------------------------------------

top_wrong_pairs = counter.most_common(
    10
)


print()
print("=" * 70)
print("가장 많이 틀린 숫자 조합 Top 10")
print("=" * 70)

print(
    "Target → Prediction : Count"
)

print("-" * 70)


for (
    target,
    pred
), count in top_wrong_pairs:

    print(
        f"{target} → {pred} "
        f": {count}"
    )


# =========================================================
# 16. Training Loss Curve 확인
# =========================================================

plt.figure(
    figsize=(8, 5)
)


plt.plot(
    range(
        1,
        len(loss_history) + 1
    ),
    loss_history,
    marker="o"
)


plt.xlabel(
    "Epoch"
)

plt.ylabel(
    "Training Loss"
)

plt.title(
    "MNIST Training Loss"
)

plt.xticks(
    range(
        1,
        len(loss_history) + 1
    )
)

plt.grid()

plt.tight_layout()

plt.show()


# =========================================================
# 17. 최종 정리
# =========================================================

print()
print("=" * 70)

print(
    "Output "
    "→ argmax "
    "→ Prediction "
    "→ Target 비교 "
    "→ Wrong Sample 추출 "
    "→ 실제 이미지 확인"
)

print("=" * 70)