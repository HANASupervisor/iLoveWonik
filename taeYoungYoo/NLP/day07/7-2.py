# Mini 실습 ② — Embedding + Position

import torch
import torch.nn as nn

torch.manual_seed(42)

# 1. 문장과 Token
sentence = "나는 오늘 학교에 간다"
tokens = sentence.split()

seq_len = len(tokens)

# 2. Token ID
token_ids = torch.tensor([0, 1, 2, 3])

# 3. Position
positions = torch.arange(seq_len)

# 4. 설정
vocab_size = 10
d_model = 8

# 5. Token Embedding
token_embedding = nn.Embedding(
    num_embeddings=vocab_size,
    embedding_dim=d_model
)

token_emb = token_embedding(token_ids)

# 6. Position Embedding
position_embedding = nn.Embedding(
    num_embeddings=seq_len,
    embedding_dim=d_model
)

pos_emb = position_embedding(positions)

# 7. Embedding + Position
input_emb = token_emb + pos_emb

# 8. 결과 확인
print("Tokens:", tokens)
print("Token IDs:", token_ids)
print("Positions:", positions)

print("\n[Shape]")
print("Token Embedding   :", token_emb.shape)
print("Position Embedding:", pos_emb.shape)
print("Final Input       :", input_emb.shape)

print("\n[첫 번째 Token 비교]")
print("Token       :", tokens[0])
print("Token Emb   :", token_emb[0])
print("Position Emb:", pos_emb[0])
print("Final Input :", input_emb[0])