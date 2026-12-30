import math
import torch
from torch import nn


torch.manual_seed(42)
torch.set_printoptions(precision=3, sci_mode=False)

def section(title):
    print(f"\n==={title}===")


def manual_attention():
    section('1. Q/K/V와 Scaled Dot-Product Attention')
    Q = torch.tensor([[1., 0.]])
    K = torch.tensor([[1., 0.], [0., 1.], [1., 1.]])
    V = torch.tensor([[10., 0.], [0., 10.], [5., 5.]])
    attention_scores = Q @ K.T
    attention_energy = attention_scores / math.sqrt(K.size(-1))
    attention_weight = torch.softmax(attention_energy, dim=-1)
    attention_output = attention_weight @ V
    print("Q K V:", Q.shape, K.shape, V.shape)
    print("scores:", attention_scores, "scaled:", attention_energy)
    print('attention weights:', attention_weight, 'sum:', attention_weight.sum(dim=-1))
    print("context vector:", attention_output)
    assert attention_scores.shape == attention_weight.shape == (1, 3)
    assert attention_output.shape == (1, 2)
    assert torch.allclose(attention_weight.sum(dim=-1), torch.ones(1))


def multihead_attention():
    section('w. Multi-Head Self-Attention')
    x = torch.randn(2, 5, 64) # batch, sequence, d_model
    attention = nn.MultiheadAttention(embed_dim=64, num_heads=4, batch_first=True)
    attention.eval()
    with torch.no_grad():
        output, per_head = attention(x, x, x, need_weights=True, average_attn_weights=False)
    print("input:", x.shape, 'output:', output.shape)
    print("head별 weight:", per_head.shape, "head_dim:", 64 // 4)
    print('첫 batch 첫 head 첫 query weight:', per_head[0, 0, 0])
    print(sum(per_head[0, 0, 0]))
    assert output.shape == x.shape
    assert per_head.shape == (2, 4, 5, 5)
    assert torch.allclose(per_head.sum(dim=-1), torch.ones(2, 4, 5), atol=1e-5)

def encoder_pipeline():
    section('3. Token -> Embedding + Position -> Transformer Encoder')
    token_ids = torch.tensor([[1, 2, 3, 4, 0], [1, 5, 6, 0, 0]])
    pad_mask = token_ids.eq(0) # True: padding 위치
    embedding = nn.Embedding(num_embeddings=10, embedding_dim=64, padding_idx=0)
    position = nn.Embedding(num_embeddings=5, embedding_dim=64)
    position_ids = torch.arange(token_ids.size(1)).unsqueeze(0)
    x = embedding(token_ids) + position(position_ids)
    layer = nn.TransformerEncoderLayer(d_model=64, nhead=4, dim_feedforward=256, dropout=0.0, batch_first=True)
    encoder = nn.TransformerEncoder(layer, num_layers=2, enable_nested_tensor=False)
    encoder.eval()
    with torch.no_grad():
        contextual = encoder(x, src_key_padding_mask=pad_mask)
    print("token ids:", token_ids.shape, "embedding + position:", x.shape)
    print("padding mask:", pad_mask)
    print('contextual representations:', contextual.shape)
    print('첫 문장 첫  token 표현 일부:', contextual[0, 0, :5])
    assert contextual.shape == (2, 5, 64)


def causal_mask_demo():
    section("4. Causal Mask: 미래 Token 가리기")
    length = 5
    mask = torch.triu(torch.ones(length, length, dtype=torch.bool), diagonal=1)
    print("mask (True = 접근 금지):\n", mask)
    assert mask.shape == (5, 5) and mask[0, 1] and not mask[1, 0]
    # 이 마스크는 생성형 self-attention의 한 동작을 시연하며 GPT 자체를 구현하지 않음.


if __name__ == '__main__':
    manual_attention()
    multihead_attention()
    encoder_pipeline()
    causal_mask_demo()
    section('완료: 결과를 캡처하고 각 shape과 mask를 설명하세요')
