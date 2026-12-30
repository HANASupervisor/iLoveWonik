# Mini 실습 ④ — Forward 내부 Shape 추적

import torch
import torch.nn as nn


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

        print("Input       :", x.shape)

        embedded = self.embedding(x)
        print("Embedding   :", embedded.shape)

        output, (hidden, cell) = self.lstm(embedded)

        print("LSTM Output :", output.shape)
        print("Hidden      :", hidden.shape)
        print("Cell        :", cell.shape)

        last_hidden = hidden[-1]
        print("Last Hidden :", last_hidden.shape)

        logits = self.fc(last_hidden)
        print("Logits      :", logits.shape)

        return logits


# Model 설정
vocab_size = 10000
embedding_dim = 64
hidden_dim = 128
num_classes = 2


# Model 생성
model = TextClassifier(
    vocab_size=vocab_size,
    embedding_dim=embedding_dim,
    hidden_dim=hidden_dim,
    num_classes=num_classes
)


# Dummy Input
dummy_input = torch.randint(
    0,
    vocab_size,
    (4, 10)
)


# Forward
model.eval()

with torch.no_grad():
    logits = model(dummy_input)