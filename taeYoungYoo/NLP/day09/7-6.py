import torch
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)


# ============================================================
# 1. 기본 설정
# ============================================================

# 사용할 BERT 모델
MODEL_NAME = "bert-base-multilingual-cased"

# Class ID → Label 이름
label_names = {
    0: "Negative",
    1: "Positive"
}

# 예측할 새로운 문장
test_text = "정말 재미있고 좋은 영화였습니다."


# ============================================================
# 2. Tokenizer / Model 불러오기
# ============================================================

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_NAME,

    # 분류 Class 개수
    # 0 = Negative
    # 1 = Positive
    # → 총 2개
    num_labels=2
)


# ============================================================
# 3. 문장 → BERT 입력 Tensor
# ============================================================

test_inputs = tokenizer(
    test_text,

    # PyTorch Tensor 형태로 반환
    return_tensors="pt"
)


# ============================================================
# 4. Evaluation Mode
# ============================================================

# 학습이 아니라 예측할 것이므로 평가 모드
model.eval()


# ============================================================
# 5. Prediction
# ============================================================

# 예측할 때는 Gradient 계산 필요 없음
with torch.no_grad():

    outputs = model(
        **test_inputs
    )

    # Class별 최종 점수
    logits = outputs.logits


# ============================================================
# 6. 가장 높은 Class 선택
# ============================================================

# dim=-1:
# 마지막 차원(Class 방향)에서 가장 큰 값의 위치를 선택
#
# 예:
# logits = [-0.5, 1.8]
#                   ↑
#                 index 1
pred_id = logits.argmax(
    dim=-1
).item()


# Class ID → Label 이름
pred_label = label_names[pred_id]


# ============================================================
# 7. 결과 출력
# ============================================================

print("Text       :", test_text)
print("Logits     :", logits)
print("Prediction :", pred_label)