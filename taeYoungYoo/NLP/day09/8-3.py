import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification


# ============================================================
# 1. 기본 설정
# ============================================================

# 사용할 사전학습 BERT 모델
MODEL_NAME = "bert-base-multilingual-cased"

# 분류할 클래스 개수
# 0 = 부정, 1 = 긍정 → 총 2개
NUM_LABELS = 2

# 한 문장을 최대 32개의 Token 자리로 맞춤
MAX_LENGTH = 32

# 숫자 Class ID → 사람이 읽는 Label
id2label = {
    0: "부정",
    1: "긍정",
}

# Label → 숫자 Class ID
label2id = {
    "부정": 0,
    "긍정": 1,
}


# ============================================================
# 2. CPU / GPU 설정
# ============================================================

# GPU 사용 가능하면 cuda, 아니면 cpu
device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


# ============================================================
# 3. Tokenizer 불러오기
# ============================================================

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)


# ============================================================
# 4. 감성분석 Classification Model 불러오기
# ============================================================

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_NAME,

    # 최종 출력 Class 개수
    # 여기서는 부정 / 긍정 → 2개
    num_labels=NUM_LABELS,

    # 예측 결과 숫자를 Label로 변환
    # 0 → "부정", 1 → "긍정"
    id2label=id2label,

    # Label을 숫자로 변환
    # "부정" → 0, "긍정" → 1
    label2id=label2id,
)

# Model을 CPU 또는 GPU로 이동
model = model.to(device)


# ============================================================
# 5. 테스트 문장
# ============================================================

text = "이 영화는 정말 재미있고 감동적이었어요."


# ============================================================
# 6. 문장 → BERT 입력 Tensor
# ============================================================

inputs = tokenizer(
    text,

    # PyTorch Tensor 형태로 반환
    return_tensors="pt",

    # 문장이 짧으면 [PAD]를 넣어서 길이를 32로 맞춤
    padding="max_length",

    # 문장이 32 Token보다 길면 뒤를 자름
    truncation=True,

    # 최종 Sequence Length = 32
    max_length=MAX_LENGTH,
)

# 입력 Tensor도 Model과 같은 Device로 이동
inputs = {
    key: value.to(device)
    for key, value in inputs.items()
}
print(inputs)

# ============================================================
# 7. Model 추론
# ============================================================

# 평가 모드
# Dropout 등을 학습할 때와 다르게 동작시킴
model.eval()

# 추론이므로 Gradient 계산하지 않음
with torch.no_grad():
    outputs = model(**inputs)


# ============================================================
# 8. Logits 확인
# ============================================================

# 모델의 최종 분류 점수
logits = outputs.logits

print("Logits:")
print(logits)

print("Logits Shape:")
print(logits.shape)

# 문장 1개 + Class 2개이므로
# Shape → [1, 2]


# ============================================================
# 9. Logits → 확률
# ============================================================

# dim=1:
# 각 문장의 Class 점수끼리 Softmax
#
# 예:
# logits = [1.2, 2.8]
#              ↓
# probs ≈ [0.168, 0.832]
probs = torch.softmax(
    logits,
    dim=1,
)

print("Probability:")
print(probs)


# ============================================================
# 10. 가장 높은 Class 선택
# ============================================================

# dim=1:
# 각 문장에서 가장 큰 Class 점수의 위치 선택
#
# 예:
# [0.168, 0.832]
#          ↑
#         index 1
pred_id = torch.argmax(
    logits,
    dim=1,
).item()


# 숫자 Class → 실제 Label
pred_label = id2label[pred_id]

# 선택된 Class의 확률
pred_prob = probs[0, pred_id].item()


# ============================================================
# 11. 최종 결과
# ============================================================

print("Prediction ID   :", pred_id)
print("Prediction Label:", pred_label)
print("Probability     :", f"{pred_prob:.4f}")