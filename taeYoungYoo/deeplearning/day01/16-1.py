import torch
import torch.nn as nn

from torch.utils.data import (
    TensorDataset,
    DataLoader
)


# --------------------------------------------------
# 1. Data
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
    [2.0],
    [4.0],
    [6.0],
    [8.0],
    [10.0],
    [12.0]
])


# --------------------------------------------------
# 2. Dataset
# --------------------------------------------------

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
        self.fc = nn.Linear(1, 1)

    def forward(self, x):
        return self.fc(x)

model = SimpleModel()

# 5. Batch Forward
for batch_index, (x_batch, y_batch) in enumerate(dataloader):
    prediction = model(x_batch)
    print(f"Batch {batch_index + 1}")
    print('input:')
    print(x_batch)
    print('Target:')
    print(y_batch)
    print('Prediction:')
    print(prediction)
    print("Input Shape:",
          x_batch
          )
    print('Prediction Shape:', prediction.shape)
    print("-" * 30)


################ 16-2 #######################
import torch
import torch.nn as nn
from torch.utils.data import (TensorDataset, DataLoader)


