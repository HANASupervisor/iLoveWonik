# Mini 실습 ② — Dataset 준비

import torch


# 1. Class 정의
label_names = {
    0: "Negative",
    1: "Positive"
}


# 2. Text 준비
texts = [
    "정말 재미있는 영화입니다.",
    "너무 지루한 영화입니다.",
    "다시 보고 싶은 영화입니다.",
    "추천하고 싶지 않은 영화입니다."
]


# 3. Label 준비
labels = [
    1,
    0,
    1,
    0
]


# 4. Text / Label 개수 확인
print("Text 개수 :", len(texts))
print("Label 개수:", len(labels))

print(
    "개수 일치:",
    len(texts) == len(labels)
)


# 5. Label Tensor 변환
labels = torch.tensor(labels)


# 6. Label Tensor 확인
print("\nLabels:", labels)
print("Label Shape:", labels.shape)
print("Label dtype:", labels.dtype)


# 7. 전체 Sample 확인
print("\n=== Dataset ===")

for i, (text, label) in enumerate(
    zip(texts, labels)
):
    label_id = label.item()

    print(
        f"Sample {i + 1}"
    )
    print("Text :", text)
    print("Label:", label_id)
    print("Class:", label_names[label_id])
    print()