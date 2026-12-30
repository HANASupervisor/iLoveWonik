# Mini 실습 ④ — Batch를 Model에 넣어보기

import torch
import torch.nn as nn

from torch.utils.data import Dataset, DataLoader
from torch.nn.utils.rnn import pad_sequence


# --------------------------------
# 1. 데이터
# --------------------------------

sequences = [
    [2, 5, 8],
    [3, 7, 8, 9, 6],
    [4, 10],
    [1, 3, 5, 6]
]

labels = [1, 0, 1, 1]


# --------------------------------
# 2. Dataset
# --------------------------------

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
# 3. collate_fn
# --------------------------------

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


# --------------------------------
# 4. DataLoader
# --------------------------------

dataloader = DataLoader(
    dataset,
    batch_size=4,
    shuffle=False,
    collate_fn=collate_fn
)


# --------------------------------
# 5. TextClassifier
# --------------------------------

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


# --------------------------------
# 6. Model 생성
# --------------------------------

model = TextClassifier(
    vocab_size=20,
    embedding_dim=64,
    hidden_dim=128,
    num_classes=2
)


# --------------------------------
# 7. 첫 Batch 가져오기
# --------------------------------

input_ids, labels = next(
    iter(dataloader)
)


# --------------------------------
# 8. Model Forward
# --------------------------------

logits = model(input_ids)


# --------------------------------
# 9. Prediction
# --------------------------------

predictions = torch.argmax(
    logits,
    dim=1
)


# --------------------------------
# 10. 결과 확인
# --------------------------------

print("Input IDs:")
print(input_ids)

print("\nLabels:")
print(labels)

print("\nLogits:")
print(logits)

print("\nPredictions:")
print(predictions)


# --------------------------------
# 11. Shape 확인
# --------------------------------

print("\n--- Shape ---")

print(
    "Input:",
    input_ids.shape
)

print(
    "Label:",
    labels.shape
)

print(
    "Logits:",
    logits.shape
)

print(
    "Prediction:",
    predictions.shape
)