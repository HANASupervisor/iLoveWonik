import torch


# --------------------------------------------------
# 1. Input / Target 준비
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
# 2. 전체 데이터 확인
# --------------------------------------------------

print("Input:")
print(x)

print("Target:")
print(y)

print(
    "Input Shape:",
    x.shape
)

print(
    "Target Shape:",
    y.shape
)


# --------------------------------------------------
# 3. Sample 확인
# --------------------------------------------------

print("\n[Sample 확인]")

for i in range(len(x)):

    print(
        f"Sample {i + 1}:",
        "Input =", x[i],
        "Target =", y[i]
    )


# --------------------------------------------------
# 4. Batch Size 설정
# --------------------------------------------------

batch_size = 2


# --------------------------------------------------
# 5. Batch로 나누기
# --------------------------------------------------

print("\n[Batch 확인]")

for start in range(0, len(x), batch_size):
    x_batch = x[
        start:start + batch_size
    ]

    y_batch = y[
        start:start + batch_size
    ]


    print("\nInput Batch:")
    print(x_batch)

    print("Target Batch:")
    print(y_batch)

    print(
        "Input Shape:",
        x_batch.shape
    )

    print(
        "Target Shape:",
        y_batch.shape
    )




################### 1-2 #####################
import torch
import torch.nn as nn


# --------------------------------------------------
# 1. 여러 Sample 준비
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
# 2. 전체 데이터 확인
# --------------------------------------------------

print("Input:")
print(x)

print("Target:")
print(y)

print("Input Shape :", x.shape)
print("Target Shape:", y.shape)


# --------------------------------------------------
# 3. Sample 확인
# --------------------------------------------------

print("\n[Samples]")

for i in range(len(x)):
    print(
        f"Sample {i}:",
        "Input =", x[i],
        "Target =", y[i]
    )


# --------------------------------------------------
# 4. Batch로 나누기
# --------------------------------------------------

batch_size = 2

print("\n[Batches]")

for start in range(
    0,
    len(x),
    batch_size
):

    x_batch = x[
        start:start + batch_size
    ]

    y_batch = y[
        start:start + batch_size
    ]

    print("\nInput Batch:")
    print(x_batch)

    print("Target Batch:")
    print(y_batch)

    print(
        "Input Shape:",
        x_batch.shape
    )

    print(
        "Target Shape:",
        y_batch.shape
    )


# --------------------------------------------------
# 5. Model
# --------------------------------------------------

model = nn.Linear(
    in_features=1,
    out_features=1
)


# --------------------------------------------------
# 6. 첫 Batch Forward
# --------------------------------------------------

x_batch = x[0:2]

prediction = model(
    x_batch
)

print("\n[Model Forward]")

print("Input Batch:")
print(x_batch)

print("Prediction:")
print(prediction)

print(
    "Prediction Shape:",
    prediction.shape
)


