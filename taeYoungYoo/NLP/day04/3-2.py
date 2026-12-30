# ============================================================
# Mini 실습 ②
# Embedding Dimension을 바꾸면?
# ============================================================

import torch
import torch.nn as nn


# ------------------------------------------------------------
# Step 1. 기본 환경 준비
# ------------------------------------------------------------

# Vocabulary에 존재하는 전체 Word ID 개수
vocab_size = 10

# 같은 Word ID를 계속 사용
# Batch Size = 1
# Sequence Length = 4
input_ids = torch.tensor([[2, 4, 1, 7]])


print("=" * 60)
print("Step 1. Input 확인")
print("=" * 60)

print("Input IDs:")
print(input_ids)

print("\nInput Shape:")
print(input_ids.shape)

print("\nBatch Size      :", input_ids.shape[0])
print("Sequence Length :", input_ids.shape[1])


# ------------------------------------------------------------
# Step 2. embedding_dim = 4
# ------------------------------------------------------------

embedding_4 = nn.Embedding(
    num_embeddings=vocab_size, # 단어의 개수
    embedding_dim=4 # 임베딩 행렬 길이
)

output_4 = embedding_4(input_ids)


print("\n" + "=" * 60)
print("Step 2. embedding_dim = 4")
print("=" * 60)

print("Output:")
print(output_4)

print("\nInput Shape:")
print(input_ids.shape)

print("Output Shape:")
print(output_4.shape)

print("Embedding Matrix Shape:")
print(embedding_4.weight.shape)

print("Parameter Count:")
print(embedding_4.weight.numel())


# ------------------------------------------------------------
# Step 3. 첫 번째 Word Vector 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 3. 첫 번째 Word Vector 확인")
print("=" * 60)

print("첫 번째 Word ID:")
print(input_ids[0, 0])

print("\n첫 번째 Word의 Embedding Vector:")
print(output_4[0, 0])

print("\nVector Shape:")
print(output_4[0, 0].shape)


# ------------------------------------------------------------
# Step 4. embedding_dim = 8
# ------------------------------------------------------------

embedding_8 = nn.Embedding(
    num_embeddings=vocab_size,
    embedding_dim=8
)

output_8 = embedding_8(input_ids)


print("\n" + "=" * 60)
print("Step 4. embedding_dim = 8")
print("=" * 60)

print("Output:")
print(output_8)

print("\nInput Shape:")
print(input_ids.shape)

print("Output Shape:")
print(output_8.shape)

print("Embedding Matrix Shape:")
print(embedding_8.weight.shape)

print("Parameter Count:")
print(embedding_8.weight.numel())


# ------------------------------------------------------------
# Step 5. 8차원 Vector 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 5. 8차원 Word Vector 확인")
print("=" * 60)

print("첫 번째 Word ID:")
print(input_ids[0, 0])

print("\n첫 번째 Word의 Embedding Vector:")
print(output_8[0, 0])

print("\nVector Shape:")
print(output_8[0, 0].shape)


# ------------------------------------------------------------
# Step 6. embedding_dim = 16
# ------------------------------------------------------------

embedding_16 = nn.Embedding(
    num_embeddings=vocab_size,
    embedding_dim=16
)

output_16 = embedding_16(input_ids)


print("\n" + "=" * 60)
print("Step 6. embedding_dim = 16")
print("=" * 60)

print("Output:")
print(output_16)

print("\nInput Shape:")
print(input_ids.shape)

print("Output Shape:")
print(output_16.shape)

print("Embedding Matrix Shape:")
print(embedding_16.weight.shape)

print("Parameter Count:")
print(embedding_16.weight.numel())


# ------------------------------------------------------------
# Step 7. 세 결과 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 7. embedding_dim 비교")
print("=" * 60)

print("embedding_dim = 4")
print("Output Shape :", output_4.shape)
print("Weight Shape :", embedding_4.weight.shape)
print("Parameters   :", embedding_4.weight.numel())

print()

print("embedding_dim = 8")
print("Output Shape :", output_8.shape)
print("Weight Shape :", embedding_8.weight.shape)
print("Parameters   :", embedding_8.weight.numel())

print()

print("embedding_dim = 16")
print("Output Shape :", output_16.shape)
print("Weight Shape :", embedding_16.weight.shape)
print("Parameters   :", embedding_16.weight.numel())


# ------------------------------------------------------------
# Step 8. 반복문으로 한 번에 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 8. 반복문으로 한 번에 비교")
print("=" * 60)

for dim in [4, 8, 16]:

    embedding = nn.Embedding(
        num_embeddings=vocab_size,
        embedding_dim=dim
    )

    output = embedding(input_ids)

    print(f"\nembedding_dim = {dim}")

    print("Input Shape  :", input_ids.shape)
    print("Output Shape :", output.shape)
    print("Weight Shape :", embedding.weight.shape)
    print("Parameters   :", embedding.weight.numel())

    print("-" * 40)


# ------------------------------------------------------------
# Step 9. 교육생 미션 ①
# embedding_dim = 32
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 9. Mission 1 - embedding_dim = 32")
print("=" * 60)

embedding_32 = nn.Embedding(
    num_embeddings=vocab_size,
    embedding_dim=32
)

output_32 = embedding_32(input_ids)

print("Input Shape:")
print(input_ids.shape)

print("\nOutput Shape:")
print(output_32.shape)

print("\nEmbedding Matrix Shape:")
print(embedding_32.weight.shape)

print("\nParameter Count:")
print(embedding_32.weight.numel())


# ------------------------------------------------------------
# Step 10. 교육생 미션 ②
# Batch Size와 Sequence Length 변경
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 10. Mission 2 - Input Shape 변경")
print("=" * 60)

new_input_ids = torch.tensor([
    [2, 4, 1, 7, 3],
    [5, 1, 8, 2, 4]
])

embedding_dim = 16

embedding = nn.Embedding(
    num_embeddings=vocab_size,
    embedding_dim=embedding_dim
)

new_output = embedding(new_input_ids)

print("Input IDs:")
print(new_input_ids)

print("\nInput Shape:")
print(new_input_ids.shape)

print("\nEmbedding Dim:")
print(embedding_dim)

print("\nOutput Shape:")
print(new_output.shape)


# ------------------------------------------------------------
# Step 11. 최종 Shape 규칙 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 11. 최종 정리")
print("=" * 60)

print("""
nn.Embedding의 Shape 변화

Input
[Batch, Sequence Length]

            ↓
        nn.Embedding
            ↓

Output
[Batch, Sequence Length, Embedding Dim]


예)

Input Shape = [1, 4]

embedding_dim = 4
→ Output Shape = [1, 4, 4]

embedding_dim = 8
→ Output Shape = [1, 4, 8]

embedding_dim = 16
→ Output Shape = [1, 4, 16]

embedding_dim = 32
→ Output Shape = [1, 4, 32]
""")