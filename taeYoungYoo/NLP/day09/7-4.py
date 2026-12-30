# Mini 실습 ④ — Model과 Optimizer

from transformers import AutoModelForSequenceClassification
from torch.optim import AdamW


# 1. Pretrained Model 이름
model_name = "bert-base-multilingual-cased"


# 2. Class 수
num_labels = 2


# 3. Classification Model
model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=num_labels
)


# 4. Class 수 확인
print(
    "Number of Labels:",
    model.config.num_labels
)


# 5. 첫 번째 Parameter 확인
first_param = next(
    model.parameters()
)

print(
    "First Parameter Shape:",
    first_param.shape
)

print(
    "requires_grad:",
    first_param.requires_grad
)


# 6. Trainable Parameter 수
trainable_params = sum(
    p.numel()
    for p in model.parameters()
    if p.requires_grad
)

print(
    "Trainable Parameters:",
    trainable_params
)


# 7. Optimizer
optimizer = AdamW(
    model.parameters(),
    lr=2e-5
)


# 8. Optimizer 확인
print(
    "Optimizer:",
    type(optimizer).__name__
)

print(
    "Learning Rate:",
    optimizer.param_groups[0]["lr"]
)