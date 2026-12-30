import torch
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)


# ============================================================
# 1. 기본 설정
# ============================================================

# 사용할 사전학습 BERT 모델
MODEL_NAME = "bert-base-multilingual-cased"

# 분류할 Class 개수
# 0 = 부정
# 1 = 중립
# 2 = 긍정
NUM_LABELS = 3

# Class ID → Label 이름
id2label = {
    0: "부정",
    1: "중립",
    2: "긍정"
}


# ============================================================
# 2. Tokenizer / Model 준비
# ============================================================

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_NAME,

    # 최종 출력 Class 개수
    # 부정 / 중립 / 긍정 → 총 3개
    num_labels=NUM_LABELS
)

# 지금은 학습이 아니라 결과 확인용
model.eval()


# ============================================================
# 3. 테스트 문장 + 정답 Label
# ============================================================

text = "영화가 정말 재미있어요."

# 이 문장의 실제 정답을 "긍정"으로 지정
# 2 = 긍정
labels = torch.tensor([2])


# ============================================================
# 4. 문장 → BERT 입력 Tensor
# ============================================================

inputs = tokenizer(
    text,

    # PyTorch Tensor로 반환
    return_tensors="pt",

    # Batch 문장 길이를 맞추기 위해 Padding
    padding=True,

    # 너무 긴 문장은 자름
    truncation=True,

    # 최대 128 Token까지만 사용
    max_length=128
)


# ============================================================
# 5. Forward + Loss 계산
# ============================================================

with torch.no_grad():

    outputs = model(
        **inputs,

        # 정답 Label을 같이 넣으면
        # 모델이 Loss까지 자동 계산
        labels=labels
    )


# Class별 점수
logits = outputs.logits

# Prediction과 Ground Truth 차이를 나타내는 Loss
loss = outputs.loss


# ============================================================
# 6. 가장 높은 Class 선택
# ============================================================

# dim=-1:
# 마지막 차원(Class 방향)에서 가장 큰 값 선택
#
# 예:
# logits = [0.2, -0.5, 1.8]
#                       ↑
#                     index 2
pred_id = logits.argmax(
    dim=-1
).item()

predicted_label = id2label[pred_id]


# ============================================================
# 7. Ground Truth 확인
# ============================================================

true_id = labels.item()
true_label = id2label[true_id]


# ============================================================
# 8. 결과 출력
# ============================================================

print("Text         :", text)
print("Logits       :", logits)
print("Prediction   :", predicted_label)
print("Ground Truth :", true_label)
print("Correct      :", pred_id == true_id)
print("Loss         :", loss.item())