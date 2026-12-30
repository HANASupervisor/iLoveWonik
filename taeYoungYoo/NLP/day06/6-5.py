# Mini 실습 ⑤ — Encoder를 여러 Layer로 쌓기

import torch
import torch.nn as nn

# -----------------------------------
# 1. Encoder Layer 하나 생성
# -----------------------------------

encoder_layer = nn.TransformerEncoderLayer(
    d_model=64,
    nhead=8,
    dim_feedforward=256,
    dropout=0.1,
    batch_first=True
)

# -----------------------------------
# 2. Encoder Layer를 3개 Stack
# -----------------------------------

encoder = nn.TransformerEncoder(
    encoder_layer,
    num_layers=3
)

# -----------------------------------
# 3. Input Tensor
# [Batch, Sequence, d_model]
# -----------------------------------

x = torch.randn(2, 5, 64)

print("Input Shape :", x.shape)

# -----------------------------------
# 4. Encoder 실행
# -----------------------------------

output = encoder(x)

# -----------------------------------
# 5. Output Shape
# -----------------------------------
print("Output Shape:", output.shape)

# -----------------------------------
# 6. Shape 비교
# -----------------------------------

print("Same Shape:", x.shape == output.shape)