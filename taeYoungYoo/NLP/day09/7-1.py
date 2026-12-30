# Mini 실습 ① — Fine-tuning 준비

import torch

from transformers import AutoTokenizer
from transformers import AutoModelForSequenceClassification
from torch.optim import AdamW


# 1. Pretrained Model
model_name = "bert-base-multilingual-cased"


# 2. Dataset
texts = [
    "정말 재미있는 영화입니다.",
    "너무 지루한 영화입니다.",
    "다시 보고 싶은 영화입니다.",
    "추천하고 싶지 않은 영화입니다."
]

labels = torch.tensor([
    1,
    0,
    1,
    0
])


# 3. Tokenizer
tokenizer = AutoTokenizer.from_pretrained(
    model_name
)


# 4. Tokenization
inputs = tokenizer(
    texts,
    padding=True,
    truncation=True,
    return_tensors="pt"
)
# print(inputs)


# 5. Classification Model
model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=2
)


# 6. Optimizer
optimizer = AdamW(
    model.parameters(),
    lr=2e-5
)


# 7. Check
print("Text 개수:", len(texts))
print("Label Shape:", labels.shape)

print(
    "input_ids Shape:",
    inputs["input_ids"].shape
)

print(
    "attention_mask Shape:",
    inputs["attention_mask"].shape
)

print(
    "Class 수:",
    model.config.num_labels
)

print(
    "Optimizer:",
    type(optimizer).__name__
)