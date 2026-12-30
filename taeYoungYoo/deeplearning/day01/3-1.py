import torch

# Input과 Target
x = torch.tensor([2.0])
target = torch.tensor([1.0])

# 여러 Weight 테스트
weights = [0.1, 0.3, 0.5, 0.7, 1.0]

for w in weights:
    weight = torch.tensor([w])

    # Forward
    prediction = x * weight

    # Loss
    loss = (prediction - target) ** 2

    print(
        f"Weight={w:.1f} | "
        f"Prediction={prediction.item():.1f} | "
        f"Target={target.item():.1f} | "
        f"Loss={loss.item():.2f}"
    )




###################### 3-2 ################################
import torch

# ========================================
# 1. Input / Target
# ========================================

x = torch.tensor([2.0])
target = torch.tensor([1.0])

print("Input :", x.item())
print("Target:", target.item())


# ========================================
# 2. 여러 Weight 직접 테스트
# ========================================

weights = [0.1, 0.3, 0.5, 0.7, 1.0]

print("\n[Weight 변경 결과]")
print("-" * 55)
print("Weight | Prediction | Target | Loss")
print("-" * 55)

for w in weights:

    weight = torch.tensor([w])

    # Forward
    prediction = x * weight

    # Squared Error
    loss = (prediction - target) ** 2

    print(
        f"{w:6.1f} | "
        f"{prediction.item():10.1f} | "
        f"{target.item():6.1f} | "
        f"{loss.item():.2f}"
    )

print("-" * 55)


# ========================================
# 3. 현재 Weight 주변 비교
# ========================================

print("\n[현재 Weight = 0.3 주변 비교]")

weights = [0.2, 0.3, 0.4]

for w in weights:

    weight = torch.tensor([w])

    prediction = x * weight
    loss = (prediction - target) ** 2

    print(
        f"Weight={w:.1f} | "
        f"Prediction={prediction.item():.1f} | "
        f"Loss={loss.item():.2f}"
    )


# ========================================
# 4. 좋은 Weight 직접 탐색
# ========================================

print("\n[Best Weight 찾기]")

weights = torch.arange(0.0, 1.1, 0.1)

best_weight = None
best_loss = float("inf")

for weight in weights:

    prediction = x * weight
    loss = (prediction - target) ** 2

    if loss.item() < best_loss:
        best_loss = loss.item()
        best_weight = weight.item()

print("Best Weight :", round(best_weight, 1))
print("Minimum Loss:", round(best_loss, 4))