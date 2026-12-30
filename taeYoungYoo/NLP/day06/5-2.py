# Mini 실습 ② — Head 수를 바꿔보자

import torch
import torch.nn as nn

# ---------------------------------
# 1. 공통 설정
# ---------------------------------

batch_size = 2
seq_len = 5
embed_dim = 512

# Input Tensor
x = torch.randn(
    batch_size,
    seq_len,
    embed_dim
)

print("입력 x shape:", x.shape)


# ---------------------------------
# 2. Head 수 변경
# ---------------------------------

for num_heads in [1, 2, 4, 8, 16]:

    # 각 Head의 Dimension
    head_dim = embed_dim // num_heads

    # Multi-Head Attention 생성
    mha = nn.MultiheadAttention(
        embed_dim=embed_dim,
        num_heads=num_heads,
        batch_first=True
    )

    # Self-Attention
    output, attn_weights = mha(x, x, x)

    # 결과 확인
    print(f"\n[Head = {num_heads}]")
    print("head_dim:", head_dim)
    print("output shape:", output.shape)
    print("attn_weights shape:", attn_weights.shape)