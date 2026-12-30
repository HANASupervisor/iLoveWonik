# Mini 실습 확장 ① — max_length 직접 변경하기

from transformers import AutoTokenizer

# 1. Tokenizer 준비
tokenizer = AutoTokenizer.from_pretrained(
    "bert-base-uncased"
)

# 2. 문장 준비
text = (
    "BERT is a powerful pretrained language model "
    "that can understand the context of a sentence."
)

# 3. 원래 Token 확인
original_tokens = tokenizer.tokenize(text)

print("Original Tokens:")
print(original_tokens)
print("Token Count:", len(original_tokens))


# 4. max_length 변경
max_lengths = [8, 12, 20]

for max_len in max_lengths:

    encoded = tokenizer(
        text,
        padding="max_length",
        truncation=True,
        max_length=max_len,
        return_tensors="pt"
    )

    # Token으로 다시 변환
    tokens = tokenizer.convert_ids_to_tokens(
        encoded["input_ids"][0]
    )

    # Padding 개수
    pad_count = tokens.count("[PAD]")

    print("\n" + "=" * 60)
    print("max_length =", max_len)

    print("\nTokens:")
    print(tokens)

    print("\ninput_ids:")
    print(encoded["input_ids"][0].tolist())

    print("\nattention_mask:")
    print(encoded["attention_mask"][0].tolist())

    if "token_type_ids" in encoded:
        print("\ntoken_type_ids:")
        print(encoded["token_type_ids"][0].tolist())

    print("\nShape:")
    print(encoded["input_ids"].shape)

    print("\nPAD Count:")
    print(pad_count)