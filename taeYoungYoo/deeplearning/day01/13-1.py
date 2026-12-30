import torch
from torch.utils.data import TensorDataset

# 1. 데이터 준비
images = torch.randn(5, 1, 28, 28)
labels = torch.tensor([0, 1, 2, 3, 4])

# 2. Dataset 생성
dataset = TensorDataset(images, labels)

# 전체 Sample 개수 확인
print('전체 Sample 개수:', len(dataset))

# 첫 번째  Sample 확인
x, y = dataset[0]

print('첫 번째 Sample')
print('Input Shape:', x.shape)
print('Target:', y.item())


# 5. Dataset 전체 확인
print("\n전체 Dataset 확인")

for idx in range(len(dataset)):

    x, y = dataset[idx]

    print(
        f"[{idx}] "
        f"x.shape={x.shape}, "
        f"y={y.item()}"
    )