import torch
from transformers import AutoTokenizer, AutoModel

# 1. Checkpoint
model_name = 'bert-base-multilingual-cased'

# 2. Tokenizer / Model
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModel.from_pretrained(model_name)
model.eval()

# 3. Text
text = '나는 영화를 정말 좋아해요.'

# 4. Tokenizer
inputs = tokenizer(text, return_tensors='pt')

# 5. Input 확인
print("=== Input ===")
for key, value in inputs.items():
    print(key, value.shape)

# 6. Token 확인
print("\n=== Token ===")

