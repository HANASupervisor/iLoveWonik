# Mini 실습 ④ — Pipeline 단계별 출력

# ============================================================
# Part 8 — Mini 실습 ④
# Pipeline 단계별 출력
#
# Raw Text
#    ↓
# Tokenization
#    ↓
# Tokens
#    ↓
# Vocabulary / Encoding
#    ↓
# Word IDs
#    ↓
# Padding
#    ↓
# Tensor
#    ↓
# Embedding
#    ↓
# LSTM
#    ↓
# Linear
#    ↓
# Logits
#    ↓
# Softmax
#    ↓
# argmax
#    ↓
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


# 결과 재현을 위한 Seed
torch.manual_seed(42)


# ============================================================
# 2. Training Data 준비
# ============================================================

texts = [
    "영화가 정말 재미있다",
    "스토리가 정말 좋다",
    "배우 연기가 훌륭하다",
    "정말 좋은 영화다",
    "다시 보고 싶은 영화다",

    "영화가 정말 재미없다",
    "스토리가 정말 지루하다",
    "배우 연기가 별로다",
    "정말 별로인 영화다",
    "다시는 보고 싶지 않다"
]


# 0 = Negative
# 1 = Positive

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
# 3. Vocabulary 만들기
# ============================================================

vocab = {
    "<PAD>": 0,
    "<UNK>": 1
}


for text in texts:

    tokens = text.split()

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
# 4. Text Encoding 함수
# ============================================================

def encode(
    text,
    vocab
):

    # 1. Tokenization
    tokens = text.strip().split()

    # 2. Token → Word ID
    sequence = [
        vocab.get(
            token,
            vocab["<UNK>"]
        )
        for token in tokens
    ]

    return sequence


# ============================================================
# 5. Encoding 확인
# ============================================================

sample_text = "영화가 정말 재미있다"

sample_sequence = encode(
    sample_text,
    vocab
)


print("\n===== Encoding Example =====")

print(
    "Raw Text :",
    sample_text
)

print(
    "Tokens   :",
    sample_text.split()
)

print(
    "Word IDs :",
    sample_sequence
)


# ============================================================
# 6. Padding 함수
# ============================================================

max_len = 6


def pad_sequence(
    sequence,
    max_len,
    pad_id
):

    # 원본 보호
    sequence = sequence.copy()

    # 너무 긴 문장
    if len(sequence) > max_len:

        sequence = sequence[:max_len]

    # 짧은 문장
    else:

        sequence += (
            [pad_id]
            *
            (
                max_len
                -
                len(sequence)
            )
        )

    return sequence


# ============================================================
# 7. Padding 확인
# ============================================================

sample_padded = pad_sequence(
    sample_sequence,
    max_len,
    vocab["<PAD>"]
)


print("\n===== Padding Example =====")

print(
    "Before Padding :",
    sample_sequence
)

print(
    "After Padding  :",
    sample_padded
)


# ============================================================
# 8. 전체 문장 Encoding + Padding
# ============================================================

encoded_texts = []


for text in texts:

    sequence = encode(
        text,
        vocab
    )

    padded_sequence = pad_sequence(
        sequence,
        max_len,
        vocab["<PAD>"]
    )

    encoded_texts.append(
        padded_sequence
    )


print("\n===== Encoded Dataset =====")

for text, ids in zip(
    texts,
    encoded_texts
):

    print(
        f"{text:20s} → {ids}"
    )


# ============================================================
# 9. Dataset Class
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
# 10. Dataset 생성
# ============================================================

dataset = ReviewDataset(
    encoded_texts,
    labels
)


print(
    "\nDataset Size :",
    len(dataset)
)


# ============================================================
# 11. DataLoader 생성
# ============================================================

batch_size = 4


dataloader = DataLoader(
    dataset,
    batch_size=batch_size,
    shuffle=True
)


# ============================================================
# 12. 첫 번째 Batch 확인
# ============================================================

inputs, batch_labels = next(
    iter(dataloader)
)


print("\n===== DataLoader =====")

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
# 13. TextClassifier
# ============================================================
#
# Input IDs
# [B, S]
#
#    ↓
#
# Embedding
# [B, S, E]
#
#    ↓
#
# LSTM
#
#    ↓
#
# hidden[-1]
# [B, H]
#
#    ↓
#
# Linear
#
#    ↓
#
# Logits
# [B, C]
#
# ============================================================


class TextClassifier(nn.Module):

    def __init__(
        self,
        vocab_size,
        embedding_dim,
        hidden_size,
        num_classes,
        padding_idx
    ):

        super().__init__()


        # Embedding
        self.embedding = nn.Embedding(
            num_embeddings=vocab_size,
            embedding_dim=embedding_dim,
            padding_idx=padding_idx
        )


        # LSTM
        self.lstm = nn.LSTM(
            input_size=embedding_dim,
            hidden_size=hidden_size,
            batch_first=True
        )


        # Classification Layer
        self.fc = nn.Linear(
            hidden_size,
            num_classes
        )


    def forward(
        self,
        x
    ):

        # --------------------------------
        # x
        # [B, S]
        # --------------------------------

        embedded = self.embedding(x)

        # --------------------------------
        # embedded
        # [B, S, E]
        # --------------------------------

        output, (
            hidden,
            cell
        ) = self.lstm(
            embedded
        )

        # --------------------------------
        # hidden
        # [num_layers, B, H]
        # --------------------------------

        sentence_vector = hidden[-1]

        # --------------------------------
        # sentence_vector
        # [B, H]
        # --------------------------------

        logits = self.fc(
            sentence_vector
        )

        # --------------------------------
        # logits
        # [B, C]
        # --------------------------------

        return logits


# ============================================================
# 14. Model Hyperparameter
# ============================================================

vocab_size = len(vocab)

embedding_dim = 16

hidden_size = 32

num_classes = 2


# ============================================================
# 15. Model 생성
# ============================================================

model = TextClassifier(
    vocab_size=vocab_size,
    embedding_dim=embedding_dim,
    hidden_size=hidden_size,
    num_classes=num_classes,
    padding_idx=vocab["<PAD>"]
)


print("\n===== Model =====")

print(model)


# ============================================================
# 16. Loss Function
# ============================================================

criterion = nn.CrossEntropyLoss()


# ============================================================
# 17. Optimizer
# ============================================================

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)


# ============================================================
# 18. Training
# ============================================================

num_epochs = 30


print("\n===== Training Start =====")


for epoch in range(
    num_epochs
):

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
        # Loss 누적
        # -------------------------

        total_loss += (
            loss.item()
        )


        # -------------------------
        # Prediction
        # -------------------------

        preds = torch.argmax(
            outputs,
            dim=1
        )


        # -------------------------
        # Accuracy
        # -------------------------

        correct += (
            preds
            ==
            batch_labels
        ).sum().item()


        total += (
            batch_labels.size(0)
        )


    # Epoch 평균 Loss
    avg_loss = (
        total_loss
        /
        len(dataloader)
    )


    # Epoch Accuracy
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
# 19. Evaluation
# ============================================================

model.eval()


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


accuracy = (
    correct
    /
    total
)


print("\n===== Evaluation =====")

print(
    f"Accuracy : "
    f"{accuracy:.4f}"
)


# ============================================================
# 20. Class Mapping
# ============================================================

class_names = {
    0: "Negative",
    1: "Positive"
}


# ============================================================
# 21. Mini 실습 ④
# Pipeline 단계별 출력 함수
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
        "Pipeline 단계별 출력"
    )

    print(
        "=" * 60
    )


    # ========================================================
    # STEP 1
    # Raw Text
    # ========================================================

    print(
        "\n1. Raw Text"
    )

    print(text)


    # ========================================================
    # STEP 2
    # Tokenization
    # ========================================================

    tokens = (
        text
        .strip()
        .split()
    )


    print(
        "\n2. Tokens"
    )

    print(tokens)


    # ========================================================
    # STEP 3
    # Token → Word ID
    # ========================================================

    sequence = [
        vocab.get(
            token,
            vocab["<UNK>"]
        )
        for token in tokens
    ]


    print(
        "\n3. Word IDs"
    )

    print(sequence)


    # ========================================================
    # STEP 4
    # <UNK> 확인
    # ========================================================

    print(
        "\n4. Token → ID Mapping"
    )


    for token, word_id in zip(
        tokens,
        sequence
    ):

        if word_id == vocab["<UNK>"]:

            print(
                f"{token:15s}"
                f" → <UNK>"
                f" → {word_id}"
            )

        else:

            print(
                f"{token:15s}"
                f" → {word_id}"
            )


    # ========================================================
    # STEP 5
    # Padding
    # ========================================================

    padded_sequence = pad_sequence(
        sequence,
        max_len,
        vocab["<PAD>"]
    )


    print(
        "\n5. Padding"
    )

    print(
        "Before :",
        sequence
    )

    print(
        "After  :",
        padded_sequence
    )


    # ========================================================
    # STEP 6
    # Tensor
    # ========================================================

    x = torch.tensor(
        padded_sequence,
        dtype=torch.long
    ).unsqueeze(0)


    print(
        "\n6. Input Tensor"
    )

    print(x)


    # ========================================================
    # STEP 7
    # Input Shape
    # ========================================================

    print(
        "\n7. Input Shape"
    )

    print(
        x.shape
    )


    # ========================================================
    # STEP 8
    # Model Forward
    # ========================================================

    model.eval()


    with torch.no_grad():

        logits = model(
            x
        )


    # ========================================================
    # STEP 9
    # Logits
    # ========================================================

    print(
        "\n8. Logits"
    )

    print(logits)


    # ========================================================
    # STEP 10
    # Logits Shape
    # ========================================================

    print(
        "\n9. Logits Shape"
    )

    print(
        logits.shape
    )


    # ========================================================
    # STEP 11
    # Probability
    # ========================================================

    probs = torch.softmax(
        logits,
        dim=1
    )


    print(
        "\n10. Probability"
    )

    print(probs)


    print(
        "\nNegative Probability :",
        f"{probs[0][0].item():.4f}"
    )


    print(
        "Positive Probability :",
        f"{probs[0][1].item():.4f}"
    )


    # ========================================================
    # STEP 12
    # Prediction
    # ========================================================

    pred = torch.argmax(
        logits,
        dim=1
    ).item()


    print(
        "\n11. Prediction Class"
    )

    print(pred)


    # ========================================================
    # STEP 13
    # Class Name
    # ========================================================

    label = class_names[
        pred
    ]


    print(
        "\n12. Result"
    )

    print(label)


    # ========================================================
    # 최종 요약
    # ========================================================

    print(
        "\n"
        + "-" * 60
    )

    print(
        "Pipeline Summary"
    )

    print(
        "-" * 60
    )


    print(
        "Raw Text   :",
        text
    )

    print(
        "Tokens     :",
        tokens
    )

    print(
        "Word IDs   :",
        sequence
    )

    print(
        "Padded IDs :",
        padded_sequence
    )

    print(
        "Input Shape:",
        list(x.shape)
    )

    print(
        "Logits     :",
        logits.tolist()
    )

    print(
        "Probability:",
        probs.tolist()
    )

    print(
        "Prediction :",
        pred
    )

    print(
        "Result     :",
        label
    )


# ============================================================
# 22. Pipeline 실행
# ============================================================

show_pipeline(
    "영화가 정말 재미있다",
    model,
    vocab,
    max_len
)


# ============================================================
# 23. 부정 문장으로 확인
# ============================================================

show_pipeline(
    "스토리가 정말 지루하다",
    model,
    vocab,
    max_len
)


# ============================================================
# 24. <UNK>가 있는 문장 확인
# ============================================================

show_pipeline(
    "영화가 정말 최고다",
    model,
    vocab,
    max_len
)


# ============================================================
# 25. 나만의 문장
# ============================================================

my_text = "영화가 정말 재미있다"


show_pipeline(
    my_text,
    model,
    vocab,
    max_len
)