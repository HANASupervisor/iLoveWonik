import torch

# 1. 문장 준비
sentence  = '나는 오늘 학교에 간다'

# 2. Token 분리
tokens = sentence.split()

# 3. Sequence Length
seq_len = len(tokens)

# 4. Position 생성
positions = torch.arange(seq_len)

# 5. 기본 결과 확인
print("Tokens:", tokens)
print("Sequence Length:", seq_len)
print("Positions:", positions)
print("Position Shape:", positions.shape)

# 6. Token과 Position 연결
# Mini 실습 ① — 위치 번호 직접 만들기

import torch

# 1. 문장 준비
sentence = "나는 오늘 학교에 간다"

# 2. Token 분리
tokens = sentence.split()

# 3. Sequence Length
seq_len = len(tokens)

# 4. Position 생성
positions = torch.arange(seq_len)

# 5. 기본 결과 확인
print("Tokens:", tokens)
print("Sequence Length:", seq_len)
print("Positions:", positions)
print("Position Shape:", positions.shape)

# 6. Token과 Position 연결
print("\n[Token → Position]")

for token, position in zip(tokens, positions):
    print(f"{token} -> Position {position.item()}")