# Mini 실습 ④ — Mask를 Score에 적용

import torch

# 1. Token
tokens = ["나는", "오늘", "학교에", "간다"]
seq_len = len(tokens)

# 2. Attention Score
scores = torch.tensor([
    [2.0, 1.0, 3.0, 4.0],
    [1.0, 3.0, 2.0, 4.0],
    [2.0, 1.0, 4.0, 3.0],
    [1.0, 2.0, 3.0, 4.0]
])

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

# 5. 결과
print("[Original Attention Score]")
print(scores)

print("\n[Causal Mask]")
print(mask)

print("\n[Masked Attention Score]")
print(masked_scores)