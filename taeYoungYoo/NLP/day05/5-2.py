import torch
import torch.nn as nn

class TextClassifier(nn.Module):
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


# 1. Hyperparameter 설정
vocab_size = 10000
embedding_dim = 64
hidden_dim = 128
num_classes = 2

# 2. Model 생성
model = TextClassifier(
    vocab_size=vocab_size,
    embedding_dim=embedding_dim,
    hidden_dim=hidden_dim,
    num_classes=num_classes
)

# 3. Model 구조 확인
print(model)

# 4. 개별 Layer 확인
print('\nEmbedding')
print(model.embedding)

print('\nLSTM:')
print(model.lstm)

print('\nLinear')
print(model.fc)

# 5. 전체 Parameter 수 확인
total_params = sum(p.numel()
                   for p in model.parameters())

print('\n전체 Parameter 수:', total_params)