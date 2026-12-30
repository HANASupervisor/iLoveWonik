# Mini 실습 — BERT 입력 구조 직접 확인하기

from transformers import AutoTokenizer

# 1. Tokenizer 준비
tokenizer = AutoTokenizer.from_pretrained(
    "bert-base-uncased"
)

# 2. 문장 준비
texts = [
    "I love NLP.",
    "BERT is a powerful model that can understand the context of a sentence very well."
]

# 3. Tokenizer 실행
encoded = tokenizer(
    texts,
    padding="max_length",
    truncation=True,
    max_length=12,
    return_tensors="pt"
)

# 4. 전체 결과 확인
print("Keys:")
print(encoded.keys())

print("\ninput_ids:")
print(encoded["input_ids"])

print("\nattention_mask:")
print(encoded["attention_mask"])

if "token_type_ids" in encoded:
    print("\ntoken_type_ids:")
    print(encoded["token_type_ids"])

# 5. Shape 확인
print("\n--- Shape ---")

for key, value in encoded.items():
    print(key, value.shape)

# 6. Token으로 다시 변환
print("\n--- Token 확인 ---")

for i in range(len(texts)):
    tokens = tokenizer.convert_ids_to_tokens(
        encoded["input_ids"][i]
    )

    print(f"\n문장 {i + 1}: {texts[i]}")
    print("Tokens:", tokens)
    print(
        "Attention Mask:",
        encoded["attention_mask"][i].tolist()
    )