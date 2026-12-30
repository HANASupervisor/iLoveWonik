import torch

x = torch.tensor(2.0)
target = torch.tensor(1.0)

weights = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6]

for value in weights:

    w = torch.tensor(
        value,
        requires_grad=True
    )

    prediction = x * w
    loss = (prediction - target) ** 2

    loss.backward()

    print(
        f"Weight={w.item():.1f}, "
        f"Prediction={prediction.item():.2f}, "
        f"Loss={loss.item():.4f}, "
        f"Gradient={w.grad.item():.4f}"
    )