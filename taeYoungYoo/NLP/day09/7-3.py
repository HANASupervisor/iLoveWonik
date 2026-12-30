# Mini 실습 ③ — Tokenizer

import torch
from transformers import AutoTokenizer


# 1. Model 이름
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


# 3. Tokenizer 준비
tokenizer = AutoTokenizer.from_pretrained(
    model_name
)


# 4. Batch Tokenization
inputs = tokenizer(
    texts,
    padding=True,
    truncation=True,
    return_tensors="pt"
)


# 5. 결과 확인
print("=== Tokenizer Keys ===")
print(inputs.keys())


print("\n=== input_ids ===")
print(inputs["input_ids"])


print("\n=== attention_mask ===")
print(inputs["attention_mask"])


# 6. Shape 확인
print("\n=== Shape ===")

print(
    "input_ids:",
    inputs["input_ids"].shape
)

print(
    "attention_mask:",
    inputs["attention_mask"].shape
)

print(
    "labels:",
    labels.shape
)


# 7. 첫 번째 Sample 확인
print("\n=== First Sample ===")

print("Original Text:")
print(texts[0])

print("\nTokens:")
print(
    tokenizer.convert_ids_to_tokens(
        inputs["input_ids"][0]
    )
)

print("\nToken IDs:")
print(
    inputs["input_ids"][0]
)

print("\nAttention Mask:")
print(
    inputs["attention_mask"][0]
)