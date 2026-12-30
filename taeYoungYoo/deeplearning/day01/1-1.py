import torch
import torch.nn as nn

# 1. 같은 초기값을 위한 Seed
torch.manual_seed(42)

# 2. Neural Network
model = nn.Sequential(
    nn.Linear(3, 4),
    nn.ReLU(),
    nn.Linear(4, 1)
)

# 3. Input
x = torch.tensor([
    [1.0, 2.0, 3.0]
])

# 4. Target
target = torch.tensor([
    [1.0]
])

# 5. Forward
with torch.no_grad():
    prediction = model(x)

# 6. Prediction 확인
print(
    "Prediction:",
    prediction.item()
)

# 7. Target 확인
print(
    "Target:",
    target.item()
)

# 8. 단순 차이 확인
difference = torch.abs(
    prediction - target
)

print(
    "Difference:",
    difference.item()
)

# 9. Parameter 확인
print("\n--- Parameters ---")

for name, param in model.named_parameters():
    print(
        name,
        param.shape
    )



################# 1 - 2 #########################\
import torch
import torch.nn as nn


# ------------------------------------------------------------
# 1. Seed
# ------------------------------------------------------------

torch.manual_seed(42)


# ------------------------------------------------------------
# 2. Model
# ------------------------------------------------------------

model = nn.Sequential(
    nn.Linear(3, 4),
    nn.ReLU(),
    nn.Linear(4, 1)
)


# ------------------------------------------------------------
# 3. Input / Target
# ------------------------------------------------------------

x = torch.tensor([
    [1.0, 2.0, 3.0]
])

target = torch.tensor([
    [1.0]
])


# ------------------------------------------------------------
# 4. 처음 Prediction
# ------------------------------------------------------------

with torch.no_grad():

    prediction = model(x)


print("=== First Prediction ===")

print(
    "Prediction:",
    prediction.item()
)

print(
    "Target:",
    target.item()
)


# ------------------------------------------------------------
# 5. 차이 확인
# ------------------------------------------------------------

difference = torch.abs(
    prediction - target
)

print(
    "Difference:",
    difference.item()
)


# ------------------------------------------------------------
# 6. Parameter 확인
# ------------------------------------------------------------

print("\n=== Parameters ===")

for name, param in model.named_parameters():

    print(
        name,
        param.shape
    )


# ------------------------------------------------------------
# 7. Weight 변경 전
# ------------------------------------------------------------

with torch.no_grad():

    before = model(x)


# ------------------------------------------------------------
# 8. Weight 변경
# ------------------------------------------------------------

with torch.no_grad():

    model[0].weight += 0.1


# ------------------------------------------------------------
# 9. Weight 변경 후
# ------------------------------------------------------------

with torch.no_grad():

    after = model(x)


print("\n=== Weight Change ===")

print(
    "Before:",
    before.item()
)

print(
    "After :",
    after.item()
)


# ------------------------------------------------------------
# 10. 여러 Input
# ----------------------------------- -------------------------

x_batch = torch.tensor([
    [1.0, 2.0, 3.0],
    [2.0, 3.0, 4.0],
    [3.0, 4.0, 5.0]
])


targets = torch.tensor([
    [1.0],
    [0.0],
    [1.0]
])


with torch.no_grad():

    predictions = model(x_batch)


differences = torch.abs(
    predictions - targets
)


print("\n=== Batch Result ===")

for i in range(len(targets)):

    print(
        f"\nSample {i + 1}"
    )

    print(
        "Prediction:",
        predictions[i].item()
    )

    print(
        "Target:",
        targets[i].item()
    )

    print(
        "Difference:",
        differences[i].item()
    )