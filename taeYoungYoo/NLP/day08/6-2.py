# ============================================================
# Mini 실습 ② — 문장을 Model에 넣어보자
#
# 목표:
# Text
#   ↓
# Tokenizer
#   ↓
# input_ids / attention_mask
#   ↓
# Classification Model
#   ↓
# Logits
#   ↓
# Shape 확인
# ============================================================


# ------------------------------------------------------------
# 0. Library Import
# ------------------------------------------------------------
import torch

from transformers import AutoTokenizer
from transformers import AutoModelForSequenceClassification


# ------------------------------------------------------------
# 1. Model Name 설정
# ------------------------------------------------------------
model_name = "bert-base-multilingual-cased"

print("Model Name:")
print(model_name)


# ------------------------------------------------------------
# 2. Tokenizer 불러오기
# ------------------------------------------------------------
tokenizer = AutoTokenizer.from_pretrained(model_name)

print("\nTokenizer 준비 완료")


# ------------------------------------------------------------
# 3. Classification Model 불러오기
# ------------------------------------------------------------
# 부정 / 중립 / 긍정
# 총 3개의 Class를 사용한다고 가정
num_labels = 3

model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=num_labels
)

print("Classification Model 준비 완료")
print("num_labels:", model.config.num_labels)


# ------------------------------------------------------------
# 4. Label Mapping
# ------------------------------------------------------------
id2label = {
    0: "부정",
    1: "중립",
    2: "긍정"
}

print("\nLabel Mapping:")
print(id2label)


# ------------------------------------------------------------
# 5. Prediction Mode
# ------------------------------------------------------------
# 현재 실습에서는 Training이 아니라
# Forward 결과를 확인하는 것이 목적
model.eval()

print("\nModel Evaluation Mode 설정 완료")


# ------------------------------------------------------------
# 6. 테스트 문장 준비
# ------------------------------------------------------------
text = "영화가 정말 재미있어요."

print("\n====================================")
print("입력 문장")
print("====================================")
print(text)


# ------------------------------------------------------------
# 7. Tokenizer 실행
# ------------------------------------------------------------
inputs = tokenizer(
    text,
    return_tensors="pt",
    padding=True,
    truncation=True,
    max_length=128
)

print("\n====================================")
print("Tokenizer 결과")
print("====================================")
print(inputs)


# ------------------------------------------------------------
# 8. input_ids 확인
# ------------------------------------------------------------
print("\n====================================")
print("input_ids")
print("====================================")

print(inputs["input_ids"])


# ------------------------------------------------------------
# 9. attention_mask 확인
# ------------------------------------------------------------
print("\n====================================")
print("attention_mask")
print("====================================")

print(inputs["attention_mask"])


# ------------------------------------------------------------
# 10. token_type_ids 확인
# ------------------------------------------------------------
# Model에 따라 token_type_ids가 없을 수도 있으므로
# 존재하는 경우에만 출력
if "token_type_ids" in inputs:

    print("\n====================================")
    print("token_type_ids")
    print("====================================")

    print(inputs["token_type_ids"])


# ------------------------------------------------------------
# 11. Input Shape 확인
# ------------------------------------------------------------
print("\n====================================")
print("Input Shape")
print("====================================")

print(
    "input_ids Shape:",
    inputs["input_ids"].shape
)

print(
    "attention_mask Shape:",
    inputs["attention_mask"].shape
)

if "token_type_ids" in inputs:

    print(
        "token_type_ids Shape:",
        inputs["token_type_ids"].shape
    )


# ------------------------------------------------------------
# Shape 해석
#
# input_ids
#
# [batch_size, sequence_length]
#
# 예:
#
# torch.Size([1, 9])
#
# 1
# → Batch Size
# → 문장 1개
#
# 9
# → Sequence Length
# → Token 개수
# ------------------------------------------------------------


# ------------------------------------------------------------
# 12. Classification Model Forward
# ------------------------------------------------------------
# Prediction 단계이므로 Gradient 계산을 하지 않음
with torch.no_grad():

    outputs = model(**inputs)


# ------------------------------------------------------------
# 13. 전체 Model Output 확인
# ------------------------------------------------------------
print("\n====================================")
print("Model Output")
print("====================================")

print(outputs)


# ------------------------------------------------------------
# 14. Logits 가져오기
# ------------------------------------------------------------
logits = outputs.logits


# ------------------------------------------------------------
# 15. Logits 확인
# ------------------------------------------------------------
print("\n====================================")
print("Logits")
print("====================================")

print(logits)


# ------------------------------------------------------------
# 16. Logits Shape 확인
# ------------------------------------------------------------
print("\n====================================")
print("Logits Shape")
print("====================================")

print(logits.shape)


# ------------------------------------------------------------
# Logits Shape 해석
#
# [batch_size, num_labels]
#
# 현재:
#
# Batch Size = 1
# num_labels = 3
#
# 따라서:
#
# [1, 3]
#
# 예:
#
# tensor([
#     [-0.31, 0.18, 0.52]
# ])
#
# 각각:
#
# Class 0 Score
# Class 1 Score
# Class 2 Score
# ------------------------------------------------------------


# ------------------------------------------------------------
# 17. Class별 Logit 확인
# ------------------------------------------------------------
print("\n====================================")
print("Class별 Logit")
print("====================================")

for class_id in range(num_labels):

    score = logits[0][class_id].item()

    print(
        f"Class {class_id} "
        f"({id2label[class_id]}) : "
        f"{score:.4f}"
    )


# ------------------------------------------------------------
# 중요
#
# 이번 Mini 실습에서는
# argmax를 실행하지 않습니다.
#
# 현재 목표:
#
# Text
#   ↓
# Tokenizer
#   ↓
# Tensor
#   ↓
# Classification Model
#   ↓
# Logits
#
# 까지만 확인합니다.
# ------------------------------------------------------------


# ------------------------------------------------------------
# 18. 전체 Pipeline Shape 정리
# ------------------------------------------------------------
print("\n====================================")
print("Pipeline Shape")
print("====================================")

print(
    "Input Shape  :",
    inputs["input_ids"].shape
)

print(
    "Logits Shape :",
    logits.shape
)

print("\nPipeline:")
print("Text")
print(" ↓")
print("Tokenizer")
print(" ↓")
print(
    f"Input {list(inputs['input_ids'].shape)}"
)
print(" ↓")
print("Classification Model")
print(" ↓")
print(
    f"Logits {list(logits.shape)}"
)