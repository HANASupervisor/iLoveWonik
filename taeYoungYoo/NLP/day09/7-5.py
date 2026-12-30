import torch

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)

from torch.optim import AdamW


# ============================================================
# 1. 기본 설정
# ============================================================

# 사용할 사전학습 BERT 모델
MODEL_NAME = "bert-base-multilingual-cased"

# 학습할 Class 개수
# 0 = 부정
# 1 = 긍정
NUM_LABELS = 2

# 학습 반복 횟수
EPOCHS = 3

# Learning Rate
LEARNING_RATE = 2e-5


# ============================================================
# 2. 간단한 학습 Dataset
# ============================================================

texts = [
    "정말 재미있는 영화입니다.",
    "너무 지루한 영화입니다.",
    "다시 보고 싶은 영화입니다.",
    "추천하고 싶지 않은 영화입니다."
]

# 각 문장의 정답 Label
#
# 1 = 긍정
# 0 = 부정
labels = torch.tensor([
    1,
    0,
    1,
    0
])


# ============================================================
# 3. Tokenizer
# ============================================================

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)


# ============================================================
# 4. 문장 → BERT 입력 Tensor
# ============================================================

inputs = tokenizer(
    texts,

    # Batch 안에서 가장 긴 문장에 맞춰 [PAD] 추가
    padding=True,

    # 모델이 처리할 수 있는 최대 길이를 넘으면 자름
    truncation=True,

    # PyTorch Tensor 형태로 반환
    return_tensors="pt"
)


# ============================================================
# 5. Classification Model
# ============================================================

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_NAME,

    # 최종 출력 Class 개수
    # Negative / Positive → 2개
    num_labels=NUM_LABELS
)


# ============================================================
# 6. Optimizer
# ============================================================

optimizer = AdamW(
    # BERT의 학습 가능한 Parameter들을 업데이트
    model.parameters(),

    # Learning Rate
    # 한 번 업데이트할 때 Parameter를 얼마나 움직일지
    lr=LEARNING_RATE
)


# ============================================================
# 7. Training Mode
# ============================================================

model.train()


# ============================================================
# 8. Fine-tuning
# ============================================================

for epoch in range(EPOCHS):

    # 이전 반복에서 계산된 Gradient 제거
    optimizer.zero_grad()

    # -------------------------
    # Forward
    # -------------------------
    outputs = model(
        **inputs,

        # 정답 Label을 같이 전달하면
        # Hugging Face가 Loss도 자동 계산
        labels=labels
    )

    # Loss 값
    loss = outputs.loss

    # -------------------------
    # Backward
    # -------------------------

    # Loss를 기준으로 각 Parameter의 Gradient 계산
    loss.backward()

    # 계산된 Gradient를 이용해 Parameter 업데이트
    optimizer.step()

    # 현재 Loss 출력
    print(
        f"Epoch {epoch + 1}, "
        f"Loss = {loss.item():.4f}"
    )