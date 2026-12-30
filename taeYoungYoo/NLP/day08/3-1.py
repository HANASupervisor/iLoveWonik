# Mini 실습 — BERT Tokenizer 직접 확인하기

from transformers import AutoTokenizer

# 1. Tokenizer 준비
tokenizer = AutoTokenizer.from_pretrained(
    "bert-base-multilingual-cased"
)

# 2. 문장 준비
text = "나는 이 영화를 너무 좋아해요!"

# 3. Token 확인
tokens = tokenizer.tokenize(text)

print("원본 문장:")
print(text)

print("\nTokens:")
print(tokens)

print("\nToken 개수:")
print(len(tokens))

# 4. Token → ID
token_ids = tokenizer.convert_tokens_to_ids(tokens)

print("\nToken IDs:")
print(token_ids)

# 5. Token ↔ ID 확인
print("\nToken -> ID")
for token, token_id in zip(tokens, token_ids):
    print(f"{token:15} -> {token_id}")

# 6. 실전 방식으로 한 번에 처리
encoded = tokenizer(
    text,
    add_special_tokens=True,
    padding=False,
    truncation=False,
    return_tensors=None
)

# 7. 전체 결과 확인
print("\nEncoded:")
print(encoded)

print("\nKeys:")
print(encoded.keys())

print("\ninput_ids:")
print(encoded["input_ids"])

print("\nattention_mask:")
print(encoded["attention_mask"])

# 8. Special Token까지 포함한 Token 확인
tokens_with_special = tokenizer.convert_ids_to_tokens(
    encoded["input_ids"]
)

print("\nModel Input Tokens:")
print(tokens_with_special)

# 9. 최종 Token ↔ ID 확인
print("\nModel Input Token -> ID")
for token, token_id in zip(
    tokens_with_special,
    encoded["input_ids"]
):
    print(f"{token:15} -> {token_id}")