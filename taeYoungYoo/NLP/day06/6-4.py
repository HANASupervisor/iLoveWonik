# Mini 실습 ④ — Encoder Layer 실행

import torch
import torch.nn as nn

# -----------------------------------
# 1. Transformer Encoder Layer
# -----------------------------------

encoder_layer = nn.TransformerEncoderLayer(
    d_model=64,
    nhead=8,
    dim_feedforward=256,
    dropout=0.1,
    batch_first=True
)

# -----------------------------------
# 2. Input Tensor
# [Batch, Sequence, d_model]
# -----------------------------------

x = torch.randn(2, 5, 64)

print("Input Shape :", x.shape)

# -----------------------------------
# 3. Encoder Layer 실행
# -----------------------------------

output = encoder_layer(x)

# -----------------------------------
# 4. Output Shape
# -----------------------------------

print("Output Shape:", output.shape)

# -----------------------------------
# 5. Shape 비교
# -----------------------------------

print("Same Shape:", x.shape == output.shape)

# -----------------------------------
# 6. 첫 번째 Token 값 일부 비교
# -----------------------------------

print("\nInput Token")
print(x[0, 0, :5])

print("\nOutput Token")
print(output[0, 0, :5])