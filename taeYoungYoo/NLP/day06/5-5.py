# 33. Mini 실습 ⑤ — Attention Weight 확인

import torch
import torch.nn as nn

# --------------------------------------------
# 1. Seed
# --------------------------------------------

torch.manual_seed(42)


# --------------------------------------------
# 2. 기본 설정
# --------------------------------------------

batch_size = 1
seq_len = 4
embed_dim = 8
num_heads = 2

head_dim = embed_dim // num_heads

print("head_dim:", head_dim)


# --------------------------------------------
# 3. Input Tensor
# --------------------------------------------

x = torch.randn(
    batch_size,
    seq_len,
    embed_dim
)

print("Input Shape:", x.shape)


# --------------------------------------------
# 4. Multi-Head Attention
# --------------------------------------------

mha = nn.MultiheadAttention(
    embed_dim=embed_dim,
    num_heads=num_heads,
    batch_first=True
)


# --------------------------------------------
# 5. 기본 Attention Weight
# --------------------------------------------

output, attn_weights = mha(
    x,
    x,
    x
)

print("\n[기본 Attention]")
print("Output Shape :", output.shape)
print("Weight Shape :", attn_weights.shape)

print("\nAttention Weight")
print(attn_weights)


# --------------------------------------------
# 6. Row Sum
# --------------------------------------------

print("\n각 Query의 Weight 합")
print(attn_weights.sum(dim=-1))


# --------------------------------------------
# 7. 첫 번째 Query 확인
# --------------------------------------------

first_query_weights = attn_weights[0, 0]

print("\nQuery 0의 Attention Weight")
print(first_query_weights)

print(
    "가장 큰 Weight의 Key:",
    first_query_weights.argmax().item()
)


# --------------------------------------------
# 8. Head별 Attention Weight
# --------------------------------------------

output, head_weights = mha(
    x,
    x,
    x,
    need_weights=True,
    average_attn_weights=False
)

print("\n[Head별 Attention]")
print("Output Shape :", output.shape)
print("Weight Shape :", head_weights.shape)


# --------------------------------------------
# 9. Head 0
# --------------------------------------------

head0 = head_weights[0, 0]

print("\nHead 0")
print(head0)

print("Head 0 Row Sum")
print(head0.sum(dim=-1))


# --------------------------------------------
# 10. Head 1
# --------------------------------------------

head1 = head_weights[0, 1]

print("\nHead 1")
print(head1)

print("Head 1 Row Sum")
print(head1.sum(dim=-1))


# --------------------------------------------
# 11. 같은 Query를 Head별 비교
# --------------------------------------------

print("\nHead 0 / Query 0")
print(head_weights[0, 0, 0])

print("\nHead 1 / Query 0")
print(head_weights[0, 1, 0])


# --------------------------------------------
# 12. Head 평균
# --------------------------------------------

manual_average = head_weights.mean(dim=1)

print("\nHead 평균 Shape")
print(manual_average.shape)

print("\nHead 평균 Weight")
print(manual_average)