import torch
import torch.nn as nn

# 1. Embedding Layer 생성
vocab_size = 10
embedding_dim = 4

embedding = nn.Embedding(
    num_embeddings=vocab_size,
    embedding_dim=embedding_dim
)

# 2. Word ID 준비
input_ids = torch.tensor([[2, 4, 1, 7]])

# 3. Embedding 실행
output = embedding(input_ids)

# 4. 결과 확인
print("Input IDs:")
print(input_ids)

print("\nInput Shape:")
print(input_ids.shape)

print("\nEmbedding Output:")
print(output)

print("\nOutput Shape:")
print(output.shape)

# 5. Embedding Matrix 확인
print("\nEmbedding Matrix Shape:")
print(embedding.weight.shape)