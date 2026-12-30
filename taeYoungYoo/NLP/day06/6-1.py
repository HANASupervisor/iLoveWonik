# Mini 실습 ① — Encoder Block 구조 찾기

import torch
import torch.nn as nn


# ============================================================
# 1. Encoder Block 구성요소 확인
# ============================================================

print("=" * 60)
print("1. Transformer Encoder Block 구성요소")
print("=" * 60)

components = [
    "Multi-Head Self-Attention",
    "Add & Norm",
    "Feed Forward Network (FFN)",
    "Add & Norm"
]

for i, component in enumerate(components, start=1):
    print(f"{i}. {component}")


# ============================================================
# 2. Encoder Block 전체 흐름 확인
# ============================================================

print("\n" + "=" * 60)
print("2. Encoder Block 전체 흐름")
print("=" * 60)

encoder_flow = [
    "Input X",
    "Multi-Head Self-Attention",
    "Add & Norm",
    "Feed Forward Network (FFN)",
    "Add & Norm",
    "Output X'"
]

for i, step in enumerate(encoder_flow):

    print(step)

    if i < len(encoder_flow) - 1:
        print("   ↓")


# ============================================================
# 3. 각 구성요소 역할 확인
# ============================================================

print("\n" + "=" * 60)
print("3. Encoder 구성요소 역할")
print("=" * 60)

roles = {
    "Multi-Head Self-Attention":
        "Token 간 관계를 계산한다.",

    "첫 번째 Add & Norm":
        "Self-Attention 결과에 Residual Connection과 "
        "Normalization을 적용한다.",

    "Feed Forward Network":
        "각 Token의 표현을 독립적으로 변환한다.",

    "두 번째 Add & Norm":
        "FFN 결과에 Residual Connection과 "
        "Normalization을 적용한다."
}

for component, role in roles.items():
    print(f"{component}")
    print(f" → {role}")
    print()


# ============================================================
# 4. Self-Attention과 FFN 차이 확인
# ============================================================

print("=" * 60)
print("4. Self-Attention vs FFN")
print("=" * 60)

print("""
Self-Attention
Token 1 ↔ Token 2 ↔ Token 3

→ Token 간 관계 계산
→ 다른 Token의 정보를 참고


Feed Forward Network

Token 1 → FFN → 새로운 Token 1 표현
Token 2 → FFN → 새로운 Token 2 표현
Token 3 → FFN → 새로운 Token 3 표현

→ 각 Token의 표현을 독립적으로 변환
""")


# ============================================================
# 5. Add & Norm 위치 확인
# ============================================================

print("=" * 60)
print("5. Add & Norm 위치")
print("=" * 60)

print("""
Multi-Head Self-Attention
          ↓
     ★ Add & Norm
          ↓
Feed Forward Network
          ↓
     ★ Add & Norm
""")


# ============================================================
# 6. Encoder Layer Stack 구조 확인
# ============================================================

print("=" * 60)
print("6. Encoder Layer Stack")
print("=" * 60)

num_layers = 3

print("Input")

for i in range(1, num_layers + 1):

    print("  ↓")
    print(f"Encoder Layer {i}")

print("  ↓")
print("Output")


# ============================================================
# 7. Input Tensor 생성
# ============================================================

print("\n" + "=" * 60)
print("7. Input Tensor")
print("=" * 60)

batch_size = 2
seq_len = 10
d_model = 64

x = torch.randn(
    batch_size,
    seq_len,
    d_model
)

print("batch_size :", batch_size)
print("seq_len    :", seq_len)
print("d_model    :", d_model)

print("\nInput Shape:", x.shape)


# ============================================================
# 8. Input Shape 의미 확인
# ============================================================

print("\n" + "=" * 60)
print("8. Input Shape 의미")
print("=" * 60)

print(f"""
Input Shape

{x.shape}

[batch_size, seq_len, d_model]

batch_size = {batch_size}
seq_len    = {seq_len}
d_model    = {d_model}
""")


# ============================================================
# 9. Output Shape 예상
# ============================================================

print("=" * 60)
print("9. Encoder Output Shape 예상")
print("=" * 60)

expected_output_shape = (
    batch_size,
    seq_len,
    d_model
)

print("Input Shape           :", tuple(x.shape))
print("Expected Output Shape :", expected_output_shape)


# ============================================================
# 10. 실제 TransformerEncoderLayer 생성
#     구조 검증용
# ============================================================

print("\n" + "=" * 60)
print("10. PyTorch TransformerEncoderLayer")
print("=" * 60)

encoder_layer = nn.TransformerEncoderLayer(
    d_model=d_model,
    nhead=8,
    dim_feedforward=256,
    dropout=0.1,
    batch_first=True
)

print(encoder_layer)


# ============================================================
# 11. Encoder Layer 실행
# ============================================================

print("\n" + "=" * 60)
print("11. Encoder Layer 실행")
print("=" * 60)

output = encoder_layer(x)

print("Input Shape :", x.shape)
print("Output Shape:", output.shape)


# ============================================================
# 12. Input / Output Shape 비교
# ============================================================

print("\n" + "=" * 60)
print("12. Input / Output Shape 비교")
print("=" * 60)

print(
    "Input과 Output Shape이 같은가?",
    x.shape == output.shape
)

