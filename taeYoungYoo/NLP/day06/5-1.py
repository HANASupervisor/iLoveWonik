import torch
import torch.nn as nn

# 기본 설정
batch_size = 2
seq_len = 5
embed_dim = 512
num_heads = 8


x = torch.randn(
    batch_size,
    seq_len,
    embed_dim
)
print(x.shape)

mha = nn.MultiheadAttention(
    embed_dim=embed_dim,
    num_heads=num_heads,
    batch_first=True
)

# 4. Self-Attention
output, attn_weights = mha(x, x, x)

# 5. 결과 확인
print("output shape:", output.shape)
print("attn_weights shape:", attn_weights.shape)