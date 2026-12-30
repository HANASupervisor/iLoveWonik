# Mini 실습 ② — Padding 직접 해보기

import torch

A = [2, 3]
B = [2, 4, 3]
C = [5, 2, 4, 3]

PAD_IDX = 0

# 가장 긴 Sequence Length
max_length = max(len(A), len(B), len(C))

# Padding 함수
def pad_sequence(sequence, max_length, pad_idx=0):
    pad_count = max_length - len(sequence)
    return sequence + [pad_idx] * pad_count

# Padding 적용
A_padded = pad_sequence(A, max_length, PAD_IDX)
B_padded = pad_sequence(B, max_length, PAD_IDX)
C_padded = pad_sequence(C, max_length, PAD_IDX)

# Batch
batch = [
    A_padded,
    B_padded,
    C_padded
]

# Tensor
x = torch.tensor(batch)

print("Max Length :", max_length)
print("A :", A_padded)
print("B :", B_padded)
print("C :", C_padded)
print()
print(x)
print("Shape :", x.shape)