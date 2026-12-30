# Mini 실습 ② — 구성요소 역할 맞히기

import torch
import torch.nn as nn

torch.manual_seed(42)


# ============================================================
# 1. Input
# ============================================================

batch_size = 1
seq_len = 3
d_model = 4

x = torch.randn(
    batch_size,
    seq_len,
    d_model
)

print("=" * 60)
print("Input")
print("=" * 60)

print("Shape:", x.shape)
print(x)


# ============================================================
# 2. Multi-Head Self-Attention
# ============================================================

self_attention = nn.MultiheadAttention(
    embed_dim=d_model,
    num_heads=2,
    batch_first=True
)

attention_output, attention_weights = self_attention(
    query=x,
    key=x,
    value=x
)

print("\n" + "=" * 60)
print("Self-Attention")
print("=" * 60)

print("Output Shape:")
print(attention_output.shape)

print("\nAttention Weights:")
print(attention_weights)


# ============================================================
# 3. 첫 번째 Add & Norm
# ============================================================

norm1 = nn.LayerNorm(d_model)

residual1 = x + attention_output
after_norm1 = norm1(residual1)

print("\n" + "=" * 60)
print("첫 번째 Add & Norm")
print("=" * 60)

print("Shape:")
print(after_norm1.shape)


# ============================================================
# 4. Feed Forward Network
# ============================================================

ffn = nn.Sequential(
    nn.Linear(d_model, 8),
    nn.ReLU(),
    nn.Linear(8, d_model)
)

ffn_output = ffn(after_norm1)

print("\n" + "=" * 60)
print("Feed Forward Network")
print("=" * 60)

print("Input Shape :")
print(after_norm1.shape)

print("Output Shape:")
print(ffn_output.shape)


# ============================================================
# 5. 두 번째 Add & Norm
# ============================================================

norm2 = nn.LayerNorm(d_model)

residual2 = after_norm1 + ffn_output
output = norm2(residual2)

print("\n" + "=" * 60)
print("두 번째 Add & Norm")
print("=" * 60)

print("Shape:")
print(output.shape)


# ============================================================
# 6. Input / Output 비교
# ============================================================

print("\n" + "=" * 60)
print("Input / Output 비교")
print("=" * 60)

print("Input Shape :", x.shape)
print("Output Shape:", output.shape)

print(
    "Same Shape:",
    x.shape == output.shape
)


# ============================================================
# 7. 구성요소 역할 정리
# ============================================================

print("\n" + "=" * 60)
print("Encoder 구성요소 역할")
print("=" * 60)

print("""
1. Multi-Head Self-Attention
   → Token 간 관계 계산

2. Add & Norm
   → Residual Connection
   → Layer Normalization

3. Feed Forward Network
   → 각 Token의 표현 변환

4. Add & Norm
   → Residual Connection
   → Layer Normalization
""")

