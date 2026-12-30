import torch
from torch.utils.data import TensorDataset, DataLoader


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
    [2.0],
    [4.0],
    [6.0],
    [8.0],
    [10.0],
    [12.0]
])


# 2. Dataset
dataset = TensorDataset(x, y)


# 3. Batch Size 비교
for batch_size in [1, 2, 3, 4]:

    print("=" * 40)
    print("Batch Size =", batch_size)
    print("=" * 40)

    dataloader = DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=False
    )

    print("Batch Count:", len(dataloader))

    for batch_index, (x_batch, y_batch) in enumerate(dataloader):

        print("\nBatch", batch_index + 1)

        print("x_batch:")
        print(x_batch)

        print("y_batch:")
        print(y_batch)

        print("Input Shape :", x_batch.shape)
        print("Target Shape:", y_batch.shape)


        