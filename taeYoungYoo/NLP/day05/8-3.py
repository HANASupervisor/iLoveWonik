# Mini 실습 ③ — 나만의 문장 Prediction

# ============================================================
# Part 8 — 리뷰 감성분석 End-to-End Pipeline
#
# Raw Text
#   ↓
# Vocabulary
#   ↓
# Encoding
#   ↓
# Padding
#   ↓
# Dataset / DataLoader
#   ↓
# Embedding
#   ↓
# LSTM
#   ↓
# Linear
#   ↓
# Training
#   ↓
# Evaluation
#   ↓
# Prediction
# ============================================================


# ============================================================
# 1. Library Import
# ============================================================

import torch
import torch.nn as nn

from torch.utils.data import (
    Dataset,
    DataLoader
)


# ============================================================
# 2. Random Seed
# ============================================================

torch.manual_seed(42)


# ============================================================
# 3. Training Dataset 준비
# ============================================================

texts = [
    "영화 정말 재미있다",
    "스토리 정말 좋다",
    "배우 연기 훌륭하다",
    "정말 좋은 영화",
    "다시 보고 싶은 영화",
    "영화 너무 재미없다",
    "스토리 정말 지루하다",
    "배우 연기 별로다",
    "정말 별로인 영화",
    "다시는 보고 싶지 않다"
]


# 0 = 부정
# 1 = 긍정

labels = [
    1,
    1,
    1,
    1,
    1,
    0,
    0,
    0,
    0,
    0
]


print("===== Training Data =====")

for text, label in zip(
    texts,
    labels
):
    print(
        f"{text} → {label}"
    )


# ============================================================
# 4. Vocabulary 만들기
# ============================================================

vocab = {
    "<PAD>": 0,
    "<UNK>": 1
}


for text in texts:

    tokens = text.strip().split()

    for token in tokens:

        if token not in vocab:

            vocab[token] = len(vocab)


print("\n===== Vocabulary =====")

for word, idx in vocab.items():

    print(
        f"{word:15s} → {idx}"
    )


print(
    "\nVocabulary Size :",
    len(vocab)
)


# ============================================================
# 5. Text Encoding 함수
# ============================================================

def encode(
    text,
    vocab
):

    # Tokenization
    tokens = text.strip().split()

    # Token → Index
    input_ids = [
        vocab.get(
            token,
            vocab["<UNK>"]
        )
        for token in tokens
    ]

    return input_ids


# ============================================================
# 6. Encoding 확인
# ============================================================

sample_text = "영화 정말 재미있다"

sample_ids = encode(
    sample_text,
    vocab
)


print("\n===== Encoding Example =====")

print(
    "Text :",
    sample_text
)

print(
    "IDs  :",
    sample_ids
)


# ============================================================
# 7. Padding 함수
# ============================================================

max_len = 6


def pad_sequence(
    input_ids,
    max_len,
    pad_id
):

    # 너무 긴 문장
    if len(input_ids) > max_len:

        input_ids = input_ids[:max_len]

    # 짧은 문장
    else:

        input_ids = (
            input_ids
            +
            [pad_id]
            * (
                max_len
                -
                len(input_ids)
            )
        )

    return input_ids


# ============================================================
# 8. Encoding + Padding 확인
# ============================================================

sample_padded = pad_sequence(
    sample_ids.copy(),
    max_len,
    vocab["<PAD>"]
)


print("\n===== Padding Example =====")

print(
    "Before :",
    sample_ids
)

print(
    "After  :",
    sample_padded
)


# ============================================================
# 9. 전체 Text Encoding + Padding
# ============================================================

encoded_texts = []


for text in texts:

    # Text → Index
    ids = encode(
        text,
        vocab
    )

    # Padding
    padded_ids = pad_sequence(
        ids,
        max_len,
        vocab["<PAD>"]
    )

    encoded_texts.append(
        padded_ids
    )


print(
    "\n===== Encoded Dataset ====="
)


for text, ids in zip(
    texts,
    encoded_texts
):

    print(
        f"{text:20s} → {ids}"
    )


# ============================================================
# 10. Dataset Class
# ============================================================

class ReviewDataset(Dataset):

    def __init__(
        self,
        encoded_texts,
        labels
    ):

        self.inputs = torch.tensor(
            encoded_texts,
            dtype=torch.long
        )

        self.labels = torch.tensor(
            labels,
            dtype=torch.long
        )

    def __len__(self):

        return len(
            self.labels
        )

    def __getitem__(
        self,
        idx
    ):

        return (
            self.inputs[idx],
            self.labels[idx]
        )


# ============================================================
# 11. Dataset 생성
# ============================================================

dataset = ReviewDataset(
    encoded_texts,
    labels
)


print(
    "\nDataset Size :",
    len(dataset)
)


sample_x, sample_y = dataset[0]


print(
    "Sample Input :",
    sample_x
)

print(
    "Sample Label :",
    sample_y
)


# ============================================================
# 12. DataLoader 생성
# ============================================================

batch_size = 4


dataloader = DataLoader(
    dataset,
    batch_size=batch_size,
    shuffle=True
)


# ============================================================
# 13. DataLoader Batch 확인
# ============================================================

inputs, batch_labels = next(
    iter(dataloader)
)


print(
    "\n===== DataLoader Batch ====="
)

print(
    "Inputs :"
)

print(inputs)


print(
    "\nLabels :"
)

print(batch_labels)


print(
    "\nInput Shape :",
    inputs.shape
)

print(
    "Label Shape :",
    batch_labels.shape
)


# ============================================================
# 14. TextClassifier
# ============================================================
#
# Input
# [Batch, Seq]
#
#       ↓
#
# Embedding
# [Batch, Seq, Embedding]
#
#       ↓
#
# LSTM
#
#       ↓
#
# Sentence Representation
# [Batch, Hidden]
#
#       ↓
#
# Linear
#
#       ↓
#
# Logits
# [Batch, num_classes]
#
# ============================================================


class TextClassifier(nn.Module):

    def __init__(
        self,
        vocab_size,
        embedding_dim,
        hidden_size,
        num_classes,
        padding_idx=0
    ):

        super().__init__()

        # -----------------------------
        # Embedding
        # -----------------------------

        self.embedding = nn.Embedding(
            num_embeddings=vocab_size,
            embedding_dim=embedding_dim,
            padding_idx=padding_idx
        )

        # -----------------------------
        # LSTM
        # -----------------------------

        self.lstm = nn.LSTM(
            input_size=embedding_dim,
            hidden_size=hidden_size,
            batch_first=True
        )

        # -----------------------------
        # Classification Layer
        # -----------------------------

        self.fc = nn.Linear(
            hidden_size,
            num_classes
        )

    def forward(
        self,
        x
    ):

        # x
        # [Batch, Seq]

        embedded = self.embedding(x)

        # embedded
        # [Batch, Seq, Embedding]

        output, (
            hidden,
            cell
        ) = self.lstm(
            embedded
        )

        # hidden
        # [num_layers, Batch, Hidden]

        sentence_vector = hidden[-1]

        # sentence_vector
        # [Batch, Hidden]

        logits = self.fc(
            sentence_vector
        )

        # logits
        # [Batch, num_classes]

        return logits


# ============================================================
# 15. Model Hyperparameter
# ============================================================

vocab_size = len(vocab)

embedding_dim = 16

hidden_size = 32

num_classes = 2


# ============================================================
# 16. Model 생성
# ============================================================

model = TextClassifier(
    vocab_size=vocab_size,
    embedding_dim=embedding_dim,
    hidden_size=hidden_size,
    num_classes=num_classes,
    padding_idx=vocab["<PAD>"]
)


print(
    "\n===== Model ====="
)

print(model)


# ============================================================
# 17. Forward Pipeline 확인
# ============================================================

inputs, batch_labels = next(
    iter(dataloader)
)


model.eval()


with torch.no_grad():

    logits = model(
        inputs
    )


print(
    "\n===== Forward Test ====="
)

print(
    "Input Shape  :",
    inputs.shape
)

print(
    "Logits Shape :",
    logits.shape
)

print(
    "\nLogits :"
)

print(logits)


preds = torch.argmax(
    logits,
    dim=1
)


print(
    "\nPrediction :",
    preds
)

print(
    "True Label :",
    batch_labels
)


# ============================================================
# 18. Loss Function
# ============================================================

criterion = nn.CrossEntropyLoss()


# ============================================================
# 19. Optimizer
# ============================================================

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)


# ============================================================
# 20. Training
# ============================================================

num_epochs = 30


print(
    "\n===== Training Start ====="
)


for epoch in range(
    num_epochs
):

    # Training Mode
    model.train()

    total_loss = 0.0

    correct = 0

    total = 0


    for (
        inputs,
        batch_labels
    ) in dataloader:

        # -------------------------
        # 1. Gradient 초기화
        # -------------------------

        optimizer.zero_grad()


        # -------------------------
        # 2. Forward
        # -------------------------

        outputs = model(
            inputs
        )


        # -------------------------
        # 3. Loss
        # -------------------------

        loss = criterion(
            outputs,
            batch_labels
        )


        # -------------------------
        # 4. Backward
        # -------------------------

        loss.backward()


        # -------------------------
        # 5. Weight Update
        # -------------------------

        optimizer.step()


        # -------------------------
        # 6. Loss 누적
        # -------------------------

        total_loss += (
            loss.item()
        )


        # -------------------------
        # 7. Prediction
        # -------------------------

        preds = torch.argmax(
            outputs,
            dim=1
        )


        # -------------------------
        # 8. Accuracy
        # -------------------------

        correct += (
            preds
            ==
            batch_labels
        ).sum().item()


        total += (
            batch_labels.size(0)
        )


    # -----------------------------
    # Epoch 결과
    # -----------------------------

    avg_loss = (
        total_loss
        /
        len(dataloader)
    )


    accuracy = (
        correct
        /
        total
    )


    print(
        f"Epoch "
        f"[{epoch + 1:02d}/{num_epochs}] "
        f"Loss: {avg_loss:.4f} "
        f"Accuracy: {accuracy:.4f}"
    )


# ============================================================
# 21. Evaluation
# ============================================================

model.eval()


eval_loss = 0.0

correct = 0

total = 0


with torch.no_grad():

    for (
        inputs,
        batch_labels
    ) in dataloader:

        outputs = model(
            inputs
        )

        loss = criterion(
            outputs,
            batch_labels
        )

        eval_loss += (
            loss.item()
        )

        preds = torch.argmax(
            outputs,
            dim=1
        )

        correct += (
            preds
            ==
            batch_labels
        ).sum().item()

        total += (
            batch_labels.size(0)
        )


eval_loss = (
    eval_loss
    /
    len(dataloader)
)


eval_accuracy = (
    correct
    /
    total
)


print(
    "\n===== Evaluation ====="
)

print(
    f"Loss     : "
    f"{eval_loss:.4f}"
)

print(
    f"Accuracy : "
    f"{eval_accuracy:.4f}"
)


# ============================================================
# 22. Class Name
# ============================================================

class_names = {
    0: "부정",
    1: "긍정"
}


# ============================================================
# 23. Prediction 함수
# ============================================================
#
# 새로운 문장
#      ↓
# Tokenization
#      ↓
# Training Vocabulary
#      ↓
# Token → Index
#      ↓
# Padding
#      ↓
# Tensor
#      ↓
# Model
#      ↓
# Logits
#      ↓
# Softmax
#      ↓
# Probability
#      ↓
# argmax
#      ↓
# Prediction
#
# ============================================================


def predict(
    text,
    model,
    vocab,
    max_len
):

    # Evaluation Mode
    model.eval()


    # -----------------------------
    # 1. Tokenization
    # -----------------------------

    tokens = (
        text
        .strip()
        .split()
    )


    # -----------------------------
    # 2. Token → Index
    # -----------------------------

    input_ids = [
        vocab.get(
            token,
            vocab["<UNK>"]
        )
        for token in tokens
    ]


    # -----------------------------
    # 3. Padding / Truncation
    # -----------------------------

    input_ids = pad_sequence(
        input_ids,
        max_len,
        vocab["<PAD>"]
    )


    # -----------------------------
    # 4. Tensor
    # -----------------------------

    input_tensor = torch.tensor(
        input_ids,
        dtype=torch.long
    ).unsqueeze(0)


    # -----------------------------
    # 5. Prediction
    # -----------------------------

    with torch.no_grad():

        logits = model(
            input_tensor
        )

        probs = torch.softmax(
            logits,
            dim=1
        )

        pred = torch.argmax(
            logits,
            dim=1
        ).item()


    return (
        pred,
        probs[0]
    )


# ============================================================
# 24. 첫 번째 문장 Prediction
# ============================================================

sentence = "영화 정말 재미있다"


pred, probs = predict(
    sentence,
    model,
    vocab,
    max_len
)


label = class_names[
    pred
]


print(
    "\n===== Prediction ====="
)

print(
    "입력 문장 :",
    sentence
)

print(
    "예측 Class :",
    pred
)

print(
    "예측 결과 :",
    label
)

print(
    f"부정 확률 : "
    f"{probs[0].item():.4f}"
)

print(
    f"긍정 확률 : "
    f"{probs[1].item():.4f}"
)


# ============================================================
# 25. 여러 문장 Prediction
# ============================================================

my_sentences = [
    "영화 정말 재미있다",
    "스토리 정말 좋다",
    "영화 너무 재미없다",
    "스토리 정말 지루하다",
    "정말 좋은 영화",
    "정말 별로인 영화"
]


print(
    "\n===== My Sentence Prediction ====="
)


for text in my_sentences:

    pred, probs = predict(
        text,
        model,
        vocab,
        max_len
    )

    label = class_names[
        pred
    ]


    print(
        "=" * 55
    )

    print(
        "입력 문장 :",
        text
    )

    print(
        "예측 Class :",
        pred
    )

    print(
        "예측 결과 :",
        label
    )

    print(
        f"부정 확률 : "
        f"{probs[0].item():.4f}"
    )

    print(
        f"긍정 확률 : "
        f"{probs[1].item():.4f}"
    )


# ============================================================
# 26. <UNK> 확인
# ============================================================

word = "최고예요"


word_id = vocab.get(
    word,
    vocab["<UNK>"]
)


print(
    "\n===== Unknown Word ====="
)

print(
    "Word :",
    word
)

print(
    "Word ID :",
    word_id
)

print(
    "<UNK> ID :",
    vocab["<UNK>"]
)


# ============================================================
# 27. Pipeline 단계별 출력 함수
# ============================================================

def show_pipeline(
    text,
    model,
    vocab,
    max_len
):

    print(
        "\n"
        + "=" * 60
    )

    print(
        "Pipeline 단계별 확인"
    )

    print(
        "=" * 60
    )


    # -----------------------------
    # 1. Raw Text
    # -----------------------------

    print(
        "\n1. Raw Text"
    )

    print(text)


    # -----------------------------
    # 2. Tokenization
    # -----------------------------

    tokens = (
        text
        .strip()
        .split()
    )


    print(
        "\n2. Tokens"
    )

    print(tokens)


    # -----------------------------
    # 3. Token → Index
    # -----------------------------

    input_ids = [
        vocab.get(
            token,
            vocab["<UNK>"]
        )
        for token in tokens
    ]


    print(
        "\n3. Word IDs"
    )

    print(input_ids)


    # -----------------------------
    # 4. Padding
    # -----------------------------

    padded_ids = pad_sequence(
        input_ids.copy(),
        max_len,
        vocab["<PAD>"]
    )


    print(
        "\n4. Padding"
    )

    print(padded_ids)


    # -----------------------------
    # 5. Tensor
    # -----------------------------

    input_tensor = torch.tensor(
        padded_ids,
        dtype=torch.long
    ).unsqueeze(0)


    print(
        "\n5. Input Tensor"
    )

    print(
        input_tensor
    )


    print(
        "\n6. Input Shape"
    )

    print(
        input_tensor.shape
    )


    # -----------------------------
    # 6. Model Forward
    # -----------------------------

    model.eval()


    with torch.no_grad():

        logits = model(
            input_tensor
        )

        probs = torch.softmax(
            logits,
            dim=1
        )


    print(
        "\n7. Logits"
    )

    print(logits)


    print(
        "\n8. Logits Shape"
    )

    print(
        logits.shape
    )


    print(
        "\n9. Probability"
    )

    print(probs)


    # -----------------------------
    # 7. Prediction
    # -----------------------------

    pred = torch.argmax(
        logits,
        dim=1
    ).item()


    label = class_names[
        pred
    ]


    print(
        "\n10. Prediction Class"
    )

    print(pred)


    print(
        "\n11. Prediction Result"
    )

    print(label)


    print(
        "\n12. Negative Probability"
    )

    print(
        f"{probs[0][0].item():.4f}"
    )


    print(
        "\n13. Positive Probability"
    )

    print(
        f"{probs[0][1].item():.4f}"
    )


# ============================================================
# 28. Pipeline 단계별 출력 실행
# ============================================================

show_pipeline(
    "영화 정말 재미있다",
    model,
    vocab,
    max_len
)


# ============================================================
# 29. <UNK>가 포함된 문장 Pipeline 확인
# ============================================================

show_pipeline(
    "영화 정말 최고예요",
    model,
    vocab,
    max_len
)