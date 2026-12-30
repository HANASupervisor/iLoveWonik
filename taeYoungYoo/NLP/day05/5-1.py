import torch
import torch.nn as nn

class TextClassifier(nn.Moudle):
    def __init__(self, vocab_size, embedding_dim, hidden_dim, num_classes):
        super().__init__()

        # 1. Embedding
        self.embedding = nn.Embedding(vocab_size, embedding_dim, padding_idx=0)

        # 2. LSTM
        self.lstm = nn.LSTM(embedding_dim, hidden_dim, batch_first=True)

        # 3. Linear
        self.fc = nn.Linear(hidden_dim, num_classes)


    def forward(self, x):
        # (Batch, Seq)
        embedded = self.embedding(x)

        # (Batch, Seq, Embed)
        output, (hidden, cell) = self.lstm(embedded)

        # (Batch, Hidden)
        last_hidden = hidden[-1]

        # (Batch, num_classes)
        logits = self.fc(last_hidden)

        return logits