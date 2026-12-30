import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification


# 1. Model 설정
model_name = "bert-base-multilingual-cased"
num_labels = 3

id2label = {
    0: "부정",
    1: "중립",
    2: "긍정"
}


# 2. Tokenizer / Model 준비
tokenizer = AutoTokenizer.from_pretrained(model_name)

model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=num_labels
)

model.eval()


# ============================================================
# Part 1. 문장 하나
# ============================================================

text = "영화가 정말 재미있어요."

inputs = tokenizer(
    text,
    return_tensors="pt",
    padding=True,
    truncation=True,
    max_length=128
)

print("Input Shape :", inputs["input_ids"].shape)

with torch.no_grad():
    outputs = model(**inputs)

logits = outputs.logits

print("Logits :", logits)
print("Logits Shape :", logits.shape)


# Class별 Logit
for class_id in range(num_labels):
    score = logits[0, class_id].item()

    print(
        f"{id2label[class_id]} : {score:.4f}"
    )


# ============================================================
# Part 2. 여러 문장 Batch
# ============================================================

texts = [
    "영화가 정말 재미있어요.",
    "그저 그랬어요.",
    "영화가 너무 지루했어요."
]

batch_inputs = tokenizer(
    texts,
    return_tensors="pt",
    padding=True,
    truncation=True,
    max_length=128
)

print("\nBatch Input Shape :", batch_inputs["input_ids"].shape)

with torch.no_grad():
    batch_outputs = model(**batch_inputs)

batch_logits = batch_outputs.logits

print("Batch Logits :")
print(batch_logits)

print("Batch Logits Shape :", batch_logits.shape)


# 문장별 Logits
for i, text in enumerate(texts):
    print(f"\n문장 {i + 1} : {text}")
    print("Logits :", batch_logits[i])