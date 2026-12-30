# Mini 실습 ② — Training 실행

import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader

texts = [
    "영화 정말 재미있다",
    "스토리 정말 좋다",
    "배우 연기 훌륭하다",
    "영화 너무 재미없다",
    "스토리 정말 지루하다",
    "배우 연기 별로다",
    "정말 좋은 영화",
    "정말 별로인 영화"
]

# 1 = Positive
# 0 = Negative
labels = [
    1,
    1,
    1,
    0,
    0,
    0,
    1,
    0
]

vocab = {
    "<PAD>": 0,
    "<UNK>": 1
}

for text in texts:
    tokens = text.split()

    for token in tokens:
        if token not in vocab:
            vocab[token] = len(vocab)

print("Vocabulary")
print(vocab)

print("\nVocabulary Size")
print(len(vocab))

def encode(text, vocab):

    tokens = text.split()

    ids = [
        vocab.get(
            token,
            vocab["<UNK>"]
        )
        for token in tokens
    ]

    return ids

sample_text = "영화 정말 재미있다"

sample_ids = encode(
    sample_text,
    vocab
)

print("Text :", sample_text)
print("IDs  :", sample_ids)

max_len = 5

def pad_sequence(
    sequence,
    max_len,
    pad_id=0
):

    # 너무 긴 문장은 자르기
    sequence = sequence[:max_len]

    # 짧은 문장은 Padding
    sequence += [
        pad_id
    ] * (max_len - len(sequence))

    return sequence

sample_padded = pad_sequence(
    sample_ids,
    max_len,
    vocab["<PAD>"]
)

print("Before Padding :", sample_ids)
print("After Padding  :", sample_padded)

encoded_texts = []

for text in texts:

    ids = encode(
        text,
        vocab
    )

    padded_ids = pad_sequence(
        ids,
        max_len,
        vocab["<PAD>"]
    )

    encoded_texts.append(
        padded_ids
    )

for text, ids in zip(
    texts,
    encoded_texts
):
    print(text)
    print(ids)
    print()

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

        return len(self.labels)

    def __getitem__(self, idx):

        return (
            self.inputs[idx],
            self.labels[idx]
        )

dataset = ReviewDataset(
    encoded_texts,
    labels
)

print("Dataset Size :", len(dataset))

x, y = dataset[0]

print("Sample Input :", x)
print("Sample Label :", y)

batch_size = 4

dataloader = DataLoader(
    dataset,
    batch_size=batch_size,
    shuffle=True
)

inputs, batch_labels = next(
    iter(dataloader)
)

print("Inputs")
print(inputs)

print("\nLabels")
print(batch_labels)

print("\nInput Shape :", inputs.shape)
print("Label Shape :", batch_labels.shape)

class TextClassifier(nn.Module):

    def __init__(
        self,
        vocab_size,
        embedding_dim,
        num_classes
    ):

        super().__init__()

        self.embedding = nn.Embedding(
            vocab_size,
            embedding_dim,
            padding_idx=0
        )

        self.fc = nn.Linear(
            embedding_dim,
            num_classes
        )

    def forward(self, x):

        # x
        # [Batch, Seq]

        embedded = self.embedding(x)

        # embedded
        # [Batch, Seq, Embedding]

        pooled = embedded.mean(dim=1)

        # pooled
        # [Batch, Embedding]

        logits = self.fc(pooled)

        # logits
        # [Batch, num_classes]

        return logits

vocab_size = len(vocab)

embedding_dim = 16

num_classes = 2

model = TextClassifier(
    vocab_size=vocab_size,
    embedding_dim=embedding_dim,
    num_classes=num_classes
)

print(model)

inputs, batch_labels = next(
    iter(dataloader)
)

model.eval()

with torch.no_grad():

    outputs = model(inputs)

print("Input Shape :", inputs.shape)

print(
    "Output Shape :",
    outputs.shape
)

print("\nLogits")
print(outputs)

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)

inputs, batch_labels = next(
    iter(dataloader)
)

model.train()

# 1. Gradient 초기화
optimizer.zero_grad()

# 2. Forward
outputs = model(inputs)

# 3. Loss
loss = criterion(
    outputs,
    batch_labels
)

# 4. Backward
loss.backward()

# 5. Weight Update
optimizer.step()

print(
    "Batch Loss :",
    loss.item()
)

num_epochs = 10

model.train()

for epoch in range(num_epochs):

    total_loss = 0.0

    for inputs, batch_labels in dataloader:

        # --------------------
        # 1. Gradient 초기화
        # --------------------

        optimizer.zero_grad()

        # --------------------
        # 2. Forward
        # --------------------

        outputs = model(inputs)

        # --------------------
        # 3. Loss
        # --------------------

        loss = criterion(
            outputs,
            batch_labels
        )

        # --------------------
        # 4. Backward
        # --------------------

        loss.backward()

        # --------------------
        # 5. Weight Update
        # --------------------

        optimizer.step()

        # --------------------
        # 6. Loss 누적
        # --------------------

        total_loss += loss.item()

    # Epoch 평균 Loss
    avg_loss = (
        total_loss /
        len(dataloader)
    )

    print(
        f"Epoch "
        f"[{epoch + 1}/{num_epochs}] "
        f"Loss: {avg_loss:.4f}"
    )

num_epochs = 10

model.train()

for epoch in range(num_epochs):

    total_loss = 0.0

    correct = 0
    total = 0

    for inputs, batch_labels in dataloader:

        # 1. Gradient 초기화
        optimizer.zero_grad()

        # 2. Forward
        outputs = model(inputs)

        # 3. Loss
        loss = criterion(
            outputs,
            batch_labels
        )

        # 4. Backward
        loss.backward()

        # 5. Weight Update
        optimizer.step()

        # --------------------
        # Loss 누적
        # --------------------

        total_loss += loss.item()

        # --------------------
        # Prediction
        # --------------------

        preds = torch.argmax(
            outputs,
            dim=1
        )

        # --------------------
        # Accuracy 계산
        # --------------------

        correct += (
            preds == batch_labels
        ).sum().item()

        total += batch_labels.size(0)

    # ------------------------
    # Epoch 결과
    # ------------------------

    avg_loss = (
        total_loss /
        len(dataloader)
    )

    accuracy = (
        correct /
        total
    )

    print(
        f"Epoch "
        f"[{epoch + 1}/{num_epochs}] "
        f"Loss: {avg_loss:.4f} "
        f"Accuracy: {accuracy:.4f}"
    )

model.eval()

total_loss = 0.0

correct = 0
total = 0

with torch.no_grad():

    for inputs, batch_labels in dataloader:

        # Forward
        outputs = model(inputs)

        # Loss
        loss = criterion(
            outputs,
            batch_labels
        )

        total_loss += loss.item()

        # Prediction
        preds = torch.argmax(
            outputs,
            dim=1
        )

        correct += (
            preds == batch_labels
        ).sum().item()

        total += batch_labels.size(0)

eval_loss = (
    total_loss /
    len(dataloader)
)

eval_accuracy = (
    correct /
    total
)

print(
    f"Evaluation Loss: "
    f"{eval_loss:.4f}"
)

print(
    f"Evaluation Accuracy: "
    f"{eval_accuracy:.4f}"
)

def predict(
    text,
    model,
    vocab,
    max_len
):

    model.eval()

    # --------------------
    # 1. Tokenization
    # --------------------

    tokens = text.split()

    # --------------------
    # 2. Token → Index
    # --------------------

    ids = [
        vocab.get(
            token,
            vocab["<UNK>"]
        )
        for token in tokens
    ]

    # --------------------
    # 3. Padding
    # --------------------

    ids = pad_sequence(
        ids,
        max_len,
        vocab["<PAD>"]
    )

    # --------------------
    # 4. Tensor
    # --------------------

    x = torch.tensor(
        [ids],
        dtype=torch.long
    )

    # --------------------
    # 5. Forward
    # --------------------

    with torch.no_grad():

        logits = model(x)

        probs = torch.softmax(
            logits,
            dim=1
        )

        pred = torch.argmax(
            logits,
            dim=1
        ).item()

    return pred, probs[0]

text = "영화 정말 재미있다"

pred, probs = predict(
    text,
    model,
    vocab,
    max_len
)

label = (
    "Positive"
    if pred == 1
    else "Negative"
)

print("Text       :", text)

print(
    "Prediction :",
    pred
)

print(
    "Result     :",
    label
)

print(
    "Negative Probability :",
    probs[0].item()
)

print(
    "Positive Probability :",
    probs[1].item()
)

def show_pipeline(
    text,
    model,
    vocab,
    max_len
):

    # 1. Raw Text
    print("1. Raw Text")
    print(text)

    # 2. Tokenization
    tokens = text.split()

    print("\n2. Tokens")
    print(tokens)

    # 3. Encoding
    ids = [
        vocab.get(
            token,
            vocab["<UNK>"]
        )
        for token in tokens
    ]

    print("\n3. Word IDs")
    print(ids)

    # 4. Padding
    padded_ids = pad_sequence(
        ids.copy(),
        max_len,
        vocab["<PAD>"]
    )

    print("\n4. Padding")
    print(padded_ids)

    # 5. Tensor
    x = torch.tensor(
        [padded_ids],
        dtype=torch.long
    )

    print("\n5. Input Tensor")
    print(x)

    print("\n6. Input Shape")
    print(x.shape)

    # 6. Forward
    model.eval()

    with torch.no_grad():

        logits = model(x)

        probs = torch.softmax(
            logits,
            dim=1
        )

    print("\n7. Logits")
    print(logits)

    print("\n8. Logits Shape")
    print(logits.shape)

    print("\n9. Probability")
    print(probs)

    # 7. Prediction
    pred = torch.argmax(
        logits,
        dim=1
    ).item()

    label = (
        "Positive"
        if pred == 1
        else "Negative"
    )

    print("\n10. Prediction")
    print(pred)

    print("\n11. Result")
    print(label)

show_pipeline(
    "영화 정말 재미있다",
    model,
    vocab,
    max_len
)
