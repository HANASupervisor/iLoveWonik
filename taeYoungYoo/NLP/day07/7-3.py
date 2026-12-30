# Mini 실습 ③ — Causal Mask 직접 만들기

import torch

# 1. Token 준비
tokens = ["나는", "오늘", "학교에", "간다"]

# 2. Sequence Length
seq_len = len(tokens)

print("Sequence Length:", seq_len)

# 3. 미래 위치 찾기
future_mask = torch.triu(
    torch.ones(seq_len, seq_len),
    diagonal=1
)

print("\n[미래 위치]")
print(future_mask)

# 4. 미래 위치를 -inf로 변경
causal_mask = future_mask.masked_fill(
    future_mask == 1,
    float('-inf')
)

print("\n[Causal Mask]")
print(causal_mask)

# 5. Shape 확인
print("\nMask Shape:", causal_mask.shape)

# 6. 위치별 참고 가능한 Token 확인
print("\n[참고 가능한 Token]")

for i, token in enumerate(tokens):
    visible_tokens = tokens[:i + 1]

    print(
        f"Position {i} ({token}) → {visible_tokens}"
    )