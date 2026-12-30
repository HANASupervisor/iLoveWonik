# ============================================================
# Mini 실습 ③ — Dummy Input 넣어보기
#
# 목표
# 1. TextClassifier Model을 만든다.
# 2. [Batch, Seq] 형태의 Dummy Input을 만든다.
# 3. Model에 Dummy Input을 넣는다.
# 4. Logits의 Shape을 확인한다.
# 5. argmax()로 Prediction을 만든다.
# ============================================================


# ------------------------------------------------------------
# Step 1. Library Import
# ------------------------------------------------------------

import torch
import torch.nn as nn


# ------------------------------------------------------------
# Step 2. TextClassifier 정의
# ------------------------------------------------------------

class TextClassifier(nn.Module):

    def __init__(
        self,
        vocab_size,
        embedding_dim,
        hidden_dim,
        num_classes
    ):
        super().__init__()

        # 1. Token Index → Word Vector
        self.embedding = nn.Embedding(
            vocab_size,
            embedding_dim,
            padding_idx=0
        )

        # 2. Word Vector Sequence → LSTM
        self.lstm = nn.LSTM(
            input_size=embedding_dim,
            hidden_size=hidden_dim,
            batch_first=True
        )

        # 3. Sentence Representation → Class Logits
        self.fc = nn.Linear(
            hidden_dim,
            num_classes
        )


    def forward(self, x):

        # x
        # [Batch, Seq]

        embedded = self.embedding(x)

        # embedded
        # [Batch, Seq, Embedding]

        output, (hidden, cell) = self.lstm(embedded)

        # output
        # [Batch, Seq, Hidden]
        #
        # hidden
        # [num_layers, Batch, Hidden]

        last_hidden = hidden[-1]

        # last_hidden
        # [Batch, Hidden]

        logits = self.fc(last_hidden)

        # logits
        # [Batch, num_classes]

        return logits


# ------------------------------------------------------------
# Step 3. Hyperparameter 설정
# ------------------------------------------------------------

vocab_size = 10000
embedding_dim = 64
hidden_dim = 128
num_classes = 2


# ------------------------------------------------------------
# Step 4. Model 생성
# ------------------------------------------------------------

model = TextClassifier(
    vocab_size=vocab_size,
    embedding_dim=embedding_dim,
    hidden_dim=hidden_dim,
    num_classes=num_classes
)


# ------------------------------------------------------------
# Step 5. Model 구조 확인
# ------------------------------------------------------------

print("=" * 60)
print("Model Structure")
print("=" * 60)

print(model)


# ------------------------------------------------------------
# Step 6. Dummy Input 설정
# ------------------------------------------------------------

batch_size = 4
seq_len = 10


# ------------------------------------------------------------
# Step 7. Dummy Input 생성
# ------------------------------------------------------------

dummy_input = torch.randint(
    low=0,
    high=vocab_size,
    size=(batch_size, seq_len)
)


# ------------------------------------------------------------
# Step 8. Dummy Input 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Dummy Input")
print("=" * 60)

print(dummy_input)


# ------------------------------------------------------------
# Step 9. Input Shape 확인
# ------------------------------------------------------------

print("\nInput Shape:")
print(dummy_input.shape)


# ------------------------------------------------------------
# Step 10. Input Data Type 확인
# ------------------------------------------------------------

print("\nInput dtype:")
print(dummy_input.dtype)


# ------------------------------------------------------------
# Step 11. Model을 평가 모드로 변경
# ------------------------------------------------------------

model.eval()


# ------------------------------------------------------------
# Step 12. Dummy Input → Model
# ------------------------------------------------------------

with torch.no_grad():

    logits = model(dummy_input)


# ------------------------------------------------------------
# Step 13. Logits 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Logits")
print("=" * 60)

print(logits)


# ------------------------------------------------------------
# Step 14. Output Shape 확인
# ------------------------------------------------------------

print("\nOutput Shape:")
print(logits.shape)


# ------------------------------------------------------------
# Step 15. Prediction 만들기
# ------------------------------------------------------------

prediction = torch.argmax(
    logits,
    dim=1
)


# ------------------------------------------------------------
# Step 16. Prediction 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Prediction")
print("=" * 60)

print(prediction)


# ------------------------------------------------------------
# Step 17. Prediction Shape 확인
# ------------------------------------------------------------

print("\nPrediction Shape:")
print(prediction.shape)


# ------------------------------------------------------------
# Step 18. 전체 Shape 정리
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Shape Summary")
print("=" * 60)

print("Input      :", dummy_input.shape)
print("Logits     :", logits.shape)
print("Prediction :", prediction.shape)