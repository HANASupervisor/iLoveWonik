# Mini 실습 ① — 전체 Forward Pipeline 확인

import torch
from torch.utils.data import Dataset, DataLoader
from torch.nn.utils.rnn import pad_sequence
import torch.nn as nn

sequences = [
    [2, 5, 8],
    [3, 7, 8, 9, 6],
    [4, 10],
    [1, 3, 5, 6]
]

labels = [1, 0, 1, 1]

def collate_fn(batch):

    sequences, labels = zip(*batch)

    sequences = [
        torch.tensor(seq)
        for seq in sequences
    ]

    input_ids = pad_sequence(
        sequences,
        batch_first=True,
        padding_value=0
    )

    labels = torch.tensor(labels)

    return input_ids, labels

class TextDataset(Dataset):

    def __init__(self, sequences, labels):
        self.sequences = sequences
        self.labels = labels

    def __len__(self):
        return len(self.sequences)

    def __getitem__(self, idx):
        return (
            self.sequences[idx],
            self.labels[idx]
        )


dataset = TextDataset(
    sequences,
    labels
)

# --------------------------------
# 4. DataLoader
# --------------------------------

dataloader = DataLoader(
    dataset,
    batch_size=4,
    shuffle=False,
    collate_fn=collate_fn
)

class TextClassifier(nn.Module):

    def __init__(
        self,
        vocab_size,
        embedding_dim,
        hidden_dim,
        num_classes
    ):
        super().__init__()

        self.embedding = nn.Embedding(
            vocab_size,
            embedding_dim,
            padding_idx=0
        )

        self.lstm = nn.LSTM(
            embedding_dim,
            hidden_dim,
            batch_first=True
        )

        self.fc = nn.Linear(
            hidden_dim,
            num_classes
        )

    def forward(self, x):

        embedded = self.embedding(x)

        output, (hidden, cell) = self.lstm(
            embedded
        )

        last_hidden = hidden[-1]

        logits = self.fc(last_hidden)

        return logits

model = TextClassifier(
    vocab_size=20,
    embedding_dim=64,
    hidden_dim=128,
    num_classes=2
)


# 1. DataLoader에서 첫 번째 Batch 가져오기
inputs, labels = next(iter(dataloader))

# 2. Batch 확인
print("=== Batch Data ===")
print("Inputs:")
print(inputs)

print("\nLabels:")
print(labels)

# 3. Shape 확인
print("\n=== Input Shape ===")
print("Input shape :", inputs.shape)
print("Label shape :", labels.shape)

# 4. Forward
model.eval()

with torch.no_grad():
    logits = model(inputs)

# 5. Model Output 확인
print("\n=== Model Output ===")
print("Logits:")
print(logits)
print("Logits shape :", logits.shape)

# 6. Prediction
preds = torch.argmax(logits, dim=1)

print("\n=== Prediction ===")
print("Predictions :", preds)
print("Prediction shape :", preds.shape)

# 7. 정답과 비교
print("\n=== Prediction vs Label ===")
print("Predictions :", preds)
print("True Labels :", labels)