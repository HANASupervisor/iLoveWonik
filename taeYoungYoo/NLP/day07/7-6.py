import torch
import torch.nn.functional as F

# 1. Token
tokens = ["나는", '오늘', '학교에', '간다']
seq_len = len(tokens)

# 2. 동일한 Attention Score
scores = torch.tensor([
    [2.0, 1.0, 3.0, 4.0],
    [1.0, 3.0, 2.0, 4.0],
    [2.0, 1.0, 4.0, 3.0],
    [1.0, 2.0, 3.0, 4.0]  
])

# Without Mask
weights_no_mask = F.softmax(scores, dim=-1)
print(f"weights_no_mask: {sum(weights_no_mask[3])}")
# With Causal Mask
mask = torch.triu(torch.ones(seq_len, seq_len), diagonal=1).bool()
print(f"mask: {mask}")

masked_scores = scores.masked_fill(mask, float('-inf'))
weights_mask = F.softmax(masked_scores, dim=-1)

# 