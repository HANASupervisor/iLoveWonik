import torch
from torch.nn.utils.rnn import pad_sequence

# --------------------------------
# 1. 길이가 다른 Sequence 준비
# --------------------------------

sequences = [
    [2, 5, 8],
    [3, 7, 8, 9, 6],
    [4, 10],
    [1, 3, 5, 6]
]


# --------------------------------
# 2. Padding 전 확인
# --------------------------------

print("=== Before Padding ===")

for i, seq in enumerate(sequences):
    print(
        f"Sequence {i}:",
        seq,
        "Length:",
        len(seq)
    )


# --------------------------------
# 3. Sequence Length 확인
# --------------------------------

lengths = [
    len(seq)
    for seq in sequences
]

print("\nSequence Lengths:", lengths)
print("Max Length:", max(lengths))


# --------------------------------
# 4. Tensor로 변환
# --------------------------------

tensor_sequences = [
    torch.tensor(seq)
    for seq in sequences
]


# --------------------------------
# 5. Padding
# --------------------------------

padded = pad_sequence(
    tensor_sequences,
    batch_first=True,
    padding_value=0
)


# --------------------------------
# 6. Padding 결과 확인
# --------------------------------

print("\n=== After Padding ===")

print(padded)


# --------------------------------
# 7. Shape 확인
# --------------------------------

print("\nPadded Shape:", padded.shape)


# --------------------------------
# 8. Sample별 결과 확인
# --------------------------------

print("\n=== Each Sample ===")

for i in range(len(padded)):
    print(
        f"Sample {i}:",
        padded[i]
    )