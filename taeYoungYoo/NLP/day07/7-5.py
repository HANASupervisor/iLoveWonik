# Mini 실습 ⑤ — Softmax까지 적용

import torch
import torch.nn.functional as F

# 1. Token
tokens = ["나는", "오늘", "학교에", "간다"]

# 2. Attention Score
scores = torch.tensor([
    [2.0, 1.0, 3.0, 4.0],
    [1.0, 3.0, 2.0, 4.0],
    [2.0, 1.0, 4.0, 3.0],
    [1.0, 2.0, 3.0, 4.0]
])

seq_len = len(tokens)

# 3. Causal Mask
mask = torch.triu(
    torch.ones(seq_len, seq_len),
    diagonal=1
).bool()

# 4. Score에 Mask 적용
masked_scores = scores.masked_fill(
    mask,
    float("-inf")
)

# 5. Softmax
attention_weights = F.softmax(
    masked_scores,
    dim=-1
)

# 6. 결과 확인
print("[Original Score]")
print(scores)

print("\n[Causal Mask]")
print(mask)

print("\n[Masked Score]")
print(masked_scores)

print("\n[Attention Weight]")
print(attention_weights)

# 7. 각 행의 합
print("\n[Row Sum]")
print(attention_weights.sum(dim=-1))