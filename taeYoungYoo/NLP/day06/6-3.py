# Mini 실습 ③ — PyTorch TransformerEncoderLayer

import torch
import torch.nn as nn

# ---------------------------------
# 1. Hyperparameter
# ---------------------------------
d_model = 64
nhead = 8
dim_feedforward = 256
dropout = 0.1

# ---------------------------------
# 2. Transformer Encoder Layer
# ---------------------------------
encoder_layer = nn.TransformerEncoderLayer(
    d_model=d_model,
    nhead=nhead,
    dim_feedforward=dim_feedforward,
    dropout=dropout,
    batch_first=True
)

# ---------------------------------
# 3. 전체 구조 확인
# ---------------------------------
print("=== TransformerEncoderLayer ===")
print(encoder_layer)

# ---------------------------------
# 4. Self-Attention 확인
# ---------------------------------
print("\n=== Self-Attention ===")
print(encoder_layer.self_attn)

# ---------------------------------
# 5. FFN 확인
# ---------------------------------
print("\n=== FFN ===")
print("Linear 1 :", encoder_layer.linear1)
print("Linear 2 :", encoder_layer.linear2)

# ---------------------------------
# 6. Layer Normalization 확인
# ---------------------------------
print("\n=== Layer Normalization ===")
print("Norm 1 :", encoder_layer.norm1)
print("Norm 2 :", encoder_layer.norm2)